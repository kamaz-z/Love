# PythonAnywhere deployment

## GitHub

1. Push this directory from the repository root.
2. On PythonAnywhere, open a Bash console and clone the repository:
   `git clone https://github.com/kamaz-z/Love.git`
3. Enter the project directory and create a virtual environment:
   `cd Love`
   `python -m venv .venv`
   `source .venv/bin/activate`
   `pip install -r requirements.txt`

## Environment variables

Set these variables in PythonAnywhere environment configuration or create a `/home/<username>/Love/.env` file:

```dotenv
DJANGO_SECRET_KEY=<a-long-random-secret>
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=<username>.pythonanywhere.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://<username>.pythonanywhere.com
```

Do not commit the real `.env` file.

## Database and static files

Run:

```bash
pip install --upgrade -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

In the PythonAnywhere Web tab:

- set Source code to `/home/<username>/Love/Love`
- set Working directory to `/home/<username>/Love/Love`
- set Virtualenv to `/home/<username>/Love/.venv`
- set WSGI file to:
  `/home/<username>/Love/Love/Love/wsgi.py`
- map URL `/static/` to `/home/<username>/Love/Love/staticfiles/`
- map URL `/media/` to `/home/<username>/Love/Love/media/`

The SQLite database and user-uploaded media are intentionally local and not required for Git deployment. Back them up separately before replacing or deleting the server copy.
