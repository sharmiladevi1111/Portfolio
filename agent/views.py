import json
import logging
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .knowledge import build_context, SYSTEM_PROMPT_TEMPLATE, rule_based_reply
from core.models import Profile

logger = logging.getLogger(__name__)

MAX_HISTORY_TURNS = 6


@csrf_exempt
@require_POST
def chat(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid request body."}, status=400)

    message = (data.get("message") or "").strip()
    history = data.get("history") or []  # [{role: 'user'|'assistant', content: str}, ...]

    if not message:
        return JsonResponse({"error": "Message cannot be empty."}, status=400)
    if len(message) > 1000:
        return JsonResponse({"error": "Message is too long."}, status=400)

    api_key = getattr(settings, "ANTHROPIC_API_KEY", None)

    if not api_key:
        reply = rule_based_reply(message)
        return JsonResponse({"reply": reply, "mode": "offline"})

    try:
        import anthropic

        client = anthropic.Anthropic(api_key=api_key)
        profile = Profile.objects.first()
        name = profile.full_name if profile else "the portfolio owner"
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(name=name, context=build_context())

        messages = []
        for turn in history[-MAX_HISTORY_TURNS:]:
            role = turn.get("role")
            content = turn.get("content")
            if role in ("user", "assistant") and content:
                messages.append({"role": role, "content": content})
        messages.append({"role": "user", "content": message})

        response = client.messages.create(
            model=getattr(settings, "ANTHROPIC_MODEL", "claude-haiku-4-5-20251001"),
            max_tokens=400,
            system=system_prompt,
            messages=messages,
        )
        reply_text = "".join(
            block.text for block in response.content if getattr(block, "type", None) == "text"
        ).strip()
        return JsonResponse({"reply": reply_text or "Sorry, I couldn't generate a response.", "mode": "ai"})

    except Exception:
        logger.exception("AI agent call failed, falling back to rule-based reply.")
        reply = rule_based_reply(message)
        return JsonResponse({"reply": reply, "mode": "offline-fallback"})
