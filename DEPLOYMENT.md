# Deploying to Render

## Prepare the repository

1. Create a private GitHub repository and upload this project. Do not commit `.env`, the local `.venv`, or media uploads; `.gitignore` excludes these. For local development, copy `.env.example` to `.env` and fill in your MySQL password.
2. In Render, create a managed PostgreSQL database and a Python web service connected to the repository.
3. Set the service build command to `bash build.sh` and start command to `gunicorn config.wsgi:application`.
4. Add these environment variables to the web service:
   - `DJANGO_SECRET_KEY`: a newly generated, long random secret.
   - `DJANGO_DEBUG`: `false`.
   - `DATABASE_URL`: Render's internal URL for the PostgreSQL database.
   - `CSRF_TRUSTED_ORIGINS`: `https://your-service-name.onrender.com`.
   - `MEDIA_ROOT`: `/var/data/media`.
5. Attach a persistent disk mounted at `/var/data` so faculty and student profile photos survive deploys. The disk is persistent storage and may have a separate charge.
6. Deploy. Django migrations and static file collection run in the build command. Create an admin account using Render's Shell with `python manage.py createsuperuser`.

The local MySQL settings remain the fallback when `DATABASE_URL` is absent. For production, use the managed PostgreSQL URL and do not run `seed_data.py`: it is intended for local demo data and can create development accounts. Migrate or import only the real college data you want on the live site.

Before sharing the site, run `python manage.py check --deploy` with the production environment configured. Keep `DEBUG=false`, use a unique secret, and restrict admin access.
