# Blogging-Platform-API

A Django REST Framework API for a personal blogging platform with full CRUD operations backed by a MySQL database.

## How It Works

```
Request → DRF View → Serializer Validation → Django ORM → MySQL
                                                              ├── Success → Serialized JSON Response
                                                              └── Error   → DRF Error Response
```

- All blog posts are stored in a **MySQL database**
- Tags are stored as a **JSONField** on the Post model and serialized automatically by DRF
- Supports **wildcard search** across title, content, and category fields using Django ORM's `icontains` lookup
- Input validation is handled by **DRF Serializers**, which return structured error messages automatically

## Prerequisites

- Python 3.8+
- MySQL server running locally
- [uv](https://github.com/astral-sh/uv) package manager

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/MazenHassanDev/Blogging-Platform-API-Django.git
cd Blogging-Platform-API-Django
```

**2. Create and activate a virtual environment using uv**
```bash
uv venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

**3. Install dependencies**
```bash
uv add django djangorestframework mysqlclient
```

**4. Set up the database**

Open MySQL Workbench or your MySQL client and run:
```sql
CREATE DATABASE blog_api;
```

Django's ORM will handle creating the tables automatically via migrations.

**5. Configure database credentials**

Open `blog_api/blog_api/settings.py` and update the `DATABASES` section:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'blog_api',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

**6. Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

**7. Run the app**
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/api/`

## API Endpoints

### Create a Post
```
POST /api/posts/
```
**Body:**
```json
{
    "title": "My First Blog Post",
    "content": "This is the content of my first blog post.",
    "category": "Technology",
    "tags": ["Tech", "Programming"]
}
```
**Response `201 Created`:**
```json
{
    "id": 1,
    "title": "My First Blog Post",
    "content": "This is the content of my first blog post.",
    "category": "Technology",
    "tags": ["Tech", "Programming"],
    "createdAt": "2026-04-05T17:46:40.939110Z",
    "updatedAt": "2026-04-05T17:46:40.939140Z"
}
```

---

### Get All Posts
```
GET /api/posts/
```
**Response `200 OK`:** Array of all blog posts

---

### Search Posts
```
GET /api/posts/?term=tech
```
Wildcard search across `title`, `content`, and `category` fields using Django ORM's case-insensitive `icontains` lookup.

**Response `200 OK`:** Array of matching blog posts

---

### Get a Single Post
```
GET /api/posts/<id>/
```
**Response `200 OK`:** Single blog post or `404 Not Found`

---

### Update a Post
```
PUT /api/posts/<id>/
```
**Body:** Same as Create Post

**Response `200 OK`:** Updated blog post or `404 Not Found`

---

### Delete a Post
```
DELETE /api/posts/<id>/
```
**Response `204 No Content`** or `404 Not Found`

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK — request succeeded |
| 201 | Created — post successfully created |
| 204 | No Content — post successfully deleted |
| 400 | Bad Request — missing or invalid fields |
| 404 | Not Found — post does not exist |

## Running Tests

Django includes a built-in test runner. Tests use a temporary database that is created and destroyed automatically — your real database is never touched.

```bash
python manage.py test posts
```

Expected output:
```
Found 11 test(s).
Creating test database for alias 'default'...
...........
Ran 11 tests in 0.065s
OK
Destroying test database for alias 'default'...
```

## Project Structure

```
Blog-API-Django/
├── blog_api/
│   ├── blog_api/              # Django project config
│   │   ├── settings.py        # Project settings (database, installed apps)
│   │   ├── urls.py            # Root URL configuration
│   │   └── wsgi.py
│   ├── posts/                 # Posts app
│   │   ├── models.py          # Post model and database schema
│   │   ├── serializers.py     # DRF serializers for validation and JSON conversion
│   │   ├── views.py           # API views (CRUD logic)
│   │   ├── urls.py            # Posts URL patterns
│   │   └── tests.py           # Automated test cases
│   └── manage.py              # Django management CLI
├── pyproject.toml             # Project dependencies (managed by uv)
├── uv.lock                    # Locked dependency versions
└── README.md                  # This file
```