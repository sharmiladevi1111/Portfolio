"""Builds a compact knowledge context about the portfolio owner for the AI agent,
and provides a rule-based fallback for when no ANTHROPIC_API_KEY is configured.
"""
import re
from core.models import Profile, Project, Experience, Education, SkillCategory


def build_context():
    profile = Profile.objects.first()
    if not profile:
        return "No profile information is available yet."

    lines = [
        f"Name: {profile.full_name}",
        f"Title: {profile.title}",
        f"Location: {profile.location}",
        f"Email: {profile.email}",
        f"Phone: {profile.phone}",
        f"GitHub: {profile.github_url}",
        f"About: {profile.bio}",
        "",
        "Skills:",
    ]
    for cat in SkillCategory.objects.prefetch_related("skills"):
        skill_names = ", ".join(s.name for s in cat.skills.all())
        lines.append(f"- {cat.name}: {skill_names}")

    lines.append("")
    lines.append("Projects:")
    for p in Project.objects.all():
        lines.append(
            f"- {p.title}: {p.tagline} | Tech: {p.tech_stack} | GitHub: {p.github_url} | Live: {p.live_url or 'N/A'}"
        )

    lines.append("")
    lines.append("Experience:")
    for e in Experience.objects.all():
        lines.append(f"- {e.role} at {e.company} ({e.start_date} - {e.end_date}): {e.description}")

    lines.append("")
    lines.append("Education:")
    for ed in Education.objects.all():
        lines.append(f"- {ed.degree}, {ed.institution} ({ed.year}) {ed.percentage}")

    return "\n".join(lines)


SYSTEM_PROMPT_TEMPLATE = """You are the friendly AI assistant embedded in {name}'s personal portfolio \
website. You answer visitor questions about {name}'s skills, projects, experience, and education, \
and help them get in touch. Be concise (2-4 sentences unless asked for detail), warm, and \
professional. Only use the information provided below - if something isn't covered, say you don't \
have that detail and suggest the visitor use the contact form. Never invent projects, employers, or \
qualifications that aren't listed.

PORTFOLIO INFORMATION:
{context}
"""


def rule_based_reply(message: str) -> str:
    """A lightweight keyword-matching fallback used when no LLM API key is configured."""
    profile = Profile.objects.first()
    msg = message.lower()

    if not profile:
        return "The portfolio content hasn't been set up yet. Please check back soon!"

    if re.search(r"\b(hi|hello|hey)\b", msg):
        return f"Hi there! I'm {profile.full_name}'s portfolio assistant. Ask me about her skills, projects, or experience."

    if "contact" in msg or "email" in msg or "reach" in msg or "hire" in msg:
        return f"You can reach {profile.full_name} at {profile.email} or {profile.phone}, or use the Contact page on this site."

    if "project" in msg or "portfolio" in msg or "work" in msg:
        projects = Project.objects.all()[:6]
        titles = "; ".join(f"{p.title} ({p.tech_stack})" for p in projects)
        return f"{profile.full_name} has built 6 deployed projects, including: {titles}. Check the Projects page for live demos and code."

    if "skill" in msg or "tech" in msg or "stack" in msg:
        cats = SkillCategory.objects.prefetch_related("skills")
        parts = [f"{c.name}: " + ", ".join(s.name for s in c.skills.all()) for c in cats]
        return "Here's the tech stack: " + " | ".join(parts)

    if "experience" in msg or "job" in msg or "company" in msg or "career" in msg:
        exps = Experience.objects.all()
        parts = [f"{e.role} at {e.company} ({e.start_date}-{e.end_date})" for e in exps]
        return f"{profile.full_name}'s experience: " + "; ".join(parts) + "."

    if "education" in msg or "degree" in msg or "college" in msg or "university" in msg or "mca" in msg:
        eds = Education.objects.all()
        parts = [f"{e.degree} from {e.institution} ({e.year})" for e in eds]
        return "Education: " + "; ".join(parts) + "."

    if "resume" in msg or "cv" in msg:
        return "You can view or download the full resume from the Resume page in the navigation menu."

    if "about" in msg or "who" in msg or "background" in msg:
        return profile.short_bio or profile.bio

    return (
        f"I can tell you about {profile.full_name}'s skills, projects, experience, education, or how "
        "to get in touch. What would you like to know?"
    )
