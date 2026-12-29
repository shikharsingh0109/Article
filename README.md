# Article Hub

## Local development

Install the dependencies, apply migrations, and start Django:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Local development uses SQLite and the local filesystem for uploaded images.

## Deploying to Vercel

Import this repository into Vercel with the repository root as the project root. Vercel detects `manage.py` and the WSGI application automatically.

Production requires persistent PostgreSQL and S3-compatible object storage. Add these environment variables to the Vercel project before deploying:

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Secret Django signing key |
| `DATABASE_URL` | PostgreSQL connection URL |
| `AWS_STORAGE_BUCKET_NAME` | Object-storage bucket for article images |
| `AWS_ACCESS_KEY_ID` | Object-storage access key |
| `AWS_SECRET_ACCESS_KEY` | Object-storage secret key |

For S3-compatible providers, also set `AWS_S3_ENDPOINT_URL` and `AWS_S3_REGION_NAME` as required by the provider. Set `DJANGO_ALLOWED_HOSTS` or `CSRF_TRUSTED_ORIGINS` if using a custom domain.

Run `python manage.py migrate` against the configured production database before serving the site for the first time. Do not use SQLite or local media storage for production: Vercel function filesystems are not persistent.
