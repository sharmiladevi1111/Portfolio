# Sharmila Devi S — Portfolio (Django)

A responsive, dynamic portfolio website built with Django, Bootstrap 5 and vanilla JS,
featuring a built-in AI assistant with **voice input and voice output** (speech-to-text
and text-to-speech), running entirely in the browser.

## ✨ Features

- Fully responsive pages: Home, About, Projects (list + detail), Resume, Contact
- Dynamic content — everything (bio, skills, projects, experience, education) is
  stored in the database and editable from the Django admin at `/admin/`
- Working contact form that saves messages to the database (viewable in admin)
- **AI Agent widget** (bottom-right chat bubble) that:
  - Answers visitor questions about skills, projects, experience, and contact info
  - Supports **voice input** (tap the mic and speak) via the Web Speech API
  - Supports **voice output** (spoken replies) via the Web Speech Synthesis API,
    with a mute/unmute toggle
  - Uses the **Claude API** for real conversational answers if you provide an
    `ANTHROPIC_API_KEY`, and automatically falls back to a built-in rule-based
    responder if no key is set — so the site works out of the box with zero cost
- Custom design system (navy/amber "developer terminal" theme), not default Bootstrap
- Production-ready: Whitenoise for static files, environment-based settings,
  PostgreSQL-ready via `DATABASE_URL`, deploy scripts for Render

## 🗂️ Project structure

```
portfolio/
├── config/            # Django project settings, root urls, wsgi/asgi
├── core/               # Main app: models, views, templates, admin, seed command
├── agent/              # AI assistant app: chat endpoint + knowledge base
├── static/             # CSS, JS (source files)
├── templates/core/     # HTML templates
├── build.sh             # Render build script (install, collectstatic, migrate, seed)
├── render.yaml           # Render Blueprint (optional one-click config)
├── requirements.txt
├── runtime.txt
└── .env.example
```

## 🖥️ Run locally in VS Code

1. **Open the folder** in VS Code (`code .` from inside `portfolio/`).

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create your `.env` file:**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and set a real `SECRET_KEY` (any long random string is fine for local
   dev). Leave `ANTHROPIC_API_KEY` blank to use the offline assistant, or paste in
   a key from https://console.anthropic.com to enable real AI-generated replies.

5. **Run migrations and seed the portfolio content:**
   ```bash
   python manage.py migrate
   python manage.py seed_data
   ```

6. **Create an admin account** (to edit content later):
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the dev server:**
   ```bash
   python manage.py runserver
   ```
   Visit **http://127.0.0.1:8000/** — the site is live. Visit
   **http://127.0.0.1:8000/admin/** to edit any content (profile, projects,
   skills, experience, education, and contact messages).

> The AI agent's voice features (mic + speech) work best in **Chrome or Edge**.
> Some browsers (like Firefox) support speech synthesis but not speech recognition.

## ☁️ Deploy to Render

### Option A — One-click Blueprint
1. Push this project to a GitHub repository.
2. In Render, choose **New → Blueprint**, connect your repo — Render will read
   `render.yaml` and configure the service automatically.
3. When prompted, paste your `ANTHROPIC_API_KEY` (optional — leave blank to run
   in offline/rule-based mode).
4. Click **Apply**. Render will run `build.sh` (install deps, collect static
   files, migrate, and seed your portfolio data) and start the site with Gunicorn.

### Option B — Manual Web Service
1. Push the project to GitHub.
2. In Render: **New → Web Service** → connect the repo.
3. Set:
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn config.wsgi:application`
4. Add environment variables:
   - `SECRET_KEY` — any long random string
   - `DEBUG` — `False`
   - `ALLOWED_HOSTS` — `.onrender.com`
   - `ANTHROPIC_API_KEY` — optional, for AI-powered chat replies
5. Deploy. Render auto-detects Python from `runtime.txt`.

### Using PostgreSQL instead of SQLite (recommended for production)
Create a free Render PostgreSQL database, then set the `DATABASE_URL` environment
variable on your web service to the connection string Render gives you — the
project already reads `DATABASE_URL` automatically via `dj-database-url`.

## ✏️ Editing your content later

All portfolio content lives in the database and is editable from `/admin/`:
Profile, Skill Categories & Skills, Projects, Experience, and Education. You
don't need to touch the templates to update your bio, add a new project, or
change your resume link.

To reset content back to the values from your original resume/requirements
document, re-run:
```bash
python manage.py seed_data
```
(safe to run repeatedly — it upserts rather than duplicating records)

## 🔊 About the AI agent's voice support

- **Speech-to-text (mic input):** uses the browser's `SpeechRecognition` API.
- **Text-to-speech (spoken replies):** uses the browser's `speechSynthesis` API.
- Both run **entirely client-side** — no extra API keys, packages, or server
  audio processing are required for voice support to work.
- The assistant's *conversational intelligence* (what it actually says) uses
  the Claude API when `ANTHROPIC_API_KEY` is set, or a built-in rule-based
  knowledge responder otherwise.
