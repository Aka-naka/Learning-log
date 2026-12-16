# Learning Log

A Django-powered blogging platform built with Python, designed to provide users with a space to create, publish, and manage written content.

## About the Project

Learning Log is a personal web development project focused on building a functional blogging platform while developing practical skills in backend development, database management, and web application architecture.

## Technologies Used

- **Python** – Core programming language
- **Django 5.2** – Backend web framework
- **SQLite** – Development database
- **HTML** – Page structure
- **Git & GitHub** – Version control and project management

## Project Structure

```text
Learning-Log/
│
├── blog/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── newblog/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

   `git clone https://github.com/Aka-naka/Learning-log.git`

2. Navigate into the project:

   `cd Learning-log`

3. Create a virtual environment:

   `python -m venv lln_env`

4. Activate it on Windows:

   `lln_env\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Run database migrations:

   `python manage.py migrate`

7. Start the development server:

   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/` in your browser.

## Development Goals

Planned improvements include:

- User authentication and profiles
- Blog creation and editing
- Search functionality
- Comments and likes
- Bookmarks and saved posts
- Personalized content discovery
- Draft management

## Project Status

Currently under development.

## Screenshots

### Homepage
![Homepage](screenshots/Homepage.png)

### Admin Dashboard
![Admin](screenshots/Admin.png)

### Post Object
![Post Object](screenshots/Post-Object.png)

### Users
![Users](screenshots/Users.png)

### Users - Additional View
![Users 2](screenshots/Users-2.png)

### Posts
![Posts](screenshots/Posts.png)

---

Built as part of my journey into software engineering, backend development, and eventually AI-driven applications.