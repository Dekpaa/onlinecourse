# Django online course with mock exam

## Run
    python -m venv venv
    venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
    pip install -r requirements.txt
    python manage.py makemigrations onlinecourse
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py seed_demo
    python manage.py runserver

## Screenshots
- 03-admin-site: log in at http://127.0.0.1:8000/admin/ and capture the home page.
- 07-final: open http://127.0.0.1:8000/onlinecourse/ (already logged in from admin),
  open the course, Start exam, tick models.py, Model and Template, Submit.
  Capture the message, score and results.

## Push to a new public GitHub repository
    git init
    git add .
    git commit -m "Django online course final project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
    git push -u origin main

## URLs to submit
Start each with https://github.com/YOUR_USERNAME/YOUR_REPO/blob/main/
- Task 1: onlinecourse/models.py
- Task 2: onlinecourse/admin.py
- Task 4: onlinecourse/templates/onlinecourse/course_details_bootstrap.html
- Task 5: onlinecourse/views.py
- Task 6: onlinecourse/urls.py
