# Django Blog API

A RESTful Blog API built with **Django** and **Django REST Framework (DRF)**.  
This project supports authentication, blog posts, comments, filtering, pagination, and interactive API documentation.

---

## Features

- User registration and authentication using **JWT**
- Create, read, update, and delete blog posts
- Comment system for posts
- Custom permissions (only authors can edit or delete their content)
- Filtering and pagination for posts
- Interactive API documentation with **Swagger** and **ReDoc**

---

## Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- Swagger / ReDoc

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/django-blog-api.git
cd django-blog-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

---

## API Documentation

Once the server is running, you can access:

- Swagger UI → `/swagger/`
- ReDoc → `/redoc/`

These provide interactive documentation for testing the API.

---

## API Endpoints

Example endpoints include:

- `/api/register/` → Register a new user
- `/api/login/` → Obtain JWT token
- `/api/posts/` → Create and view blog posts
- `/api/comments/` → Comment on posts

---

## Project Status

This project was built as part of my backend development journey with **Django REST Framework**, focusing on authentication, permissions, and API design.

Future improvements may include:

- Likes or reactions for posts
- User profiles
- PostgreSQL integration
- Deployment to a cloud platform

---

⭐ If you find this project useful, feel free to fork or contribute.
