# Django LMS

A small, responsive LMS with instructors, students, courses, lessons, enrollments, search/filter, pagination, uploads, signals, and emails.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # create admin
python manage.py runserver
```

Load sample data (optional):
```bash
python manage.py loaddata create_users_courses.json
```

Weekly report emails (console backend prints to terminal):
```bash
python manage.py send_weekly_progress_reports
```
