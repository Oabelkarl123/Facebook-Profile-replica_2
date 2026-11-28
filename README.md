# Facebook-style Profile Page (Django)

A fresh Django project for a school activity. It includes a profile page, profile-picture upload, static CSS, and media-file handling.

## 1. Install

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## 2. Prepare the database

```bash
python manage.py makemigrations profiles
python manage.py migrate
```

## 3. Run

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## 4. Profile picture upload

Click **Edit profile photo**, choose an image (JPG, PNG, or WEBP), then click **Save photo**.
The uploaded file is stored under `media/profile_pictures/`.

## Static and media configuration

- CSS: `profiles/static/profiles/css/style.css`
- Uploaded images: `media/`
- `STATIC_URL`, `STATICFILES_DIRS`, `MEDIA_URL`, and `MEDIA_ROOT` are configured in `config/settings.py`.
- In development, Django serves static and media files through `config/urls.py`.

This project is designed to run locally with Django's development server. For production hosting, configure persistent media storage and a production static-file server; local `media/` storage is not persistent on serverless platforms such as Vercel.
