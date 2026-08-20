#!/usr/bin/env bash
# Render build script
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate

# Seed the portfolio content on first deploy (safe to re-run; it upserts).
python manage.py seed_data
python manage.py createsuperuser --noinput || true
