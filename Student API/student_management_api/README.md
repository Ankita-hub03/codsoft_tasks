# Student Record Management API

A simple REST API built using **Django** and **Django REST Framework** to manage students, courses, and enrollments.

---

## Features

- Student CRUD Operations
- Course CRUD Operations
- Enrollment CRUD Operations
- Search
- Filtering
- Sorting
- Pagination
- Input Validation
- Proper HTTP Status Codes

---

## Technologies Used

- Python
- Django
- Django REST Framework
- django-filter
- SQLite

---

## Project Structure

student-record-api/

├── config/

├── students/

├── courses/

├── enrollments/

├── manage.py

├── requirements.txt

└── README.md

---

## Installation

### Clone the project

```bash
git clone <repository-url>
```

Go inside the project

```bash
cd student-record-api
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

Install packages

```bash
pip install -r requirements.txt
```

Apply migrations

```bash
python manage.py migrate
```

Run server

```bash
python manage.py runserver
```

Server URL

```
http://127.0.0.1:8000/
```

---

## API Endpoints

### Students

| Method | Endpoint |
|---------|----------|
| GET | /api/students/ |
| POST | /api/students/ |
| GET | /api/students/<id>/ |
| PUT | /api/students/<id>/ |
| DELETE | /api/students/<id>/ |

---

### Courses

| Method | Endpoint |
|---------|----------|
| GET | /api/courses/ |
| POST | /api/courses/ |
| GET | /api/courses/<id>/ |
| PUT | /api/courses/<id>/ |
| DELETE | /api/courses/<id>/ |

---

### Enrollments

| Method | Endpoint |
|---------|----------|
| GET | /api/enrollments/ |
| POST | /api/enrollments/ |
| GET | /api/enrollments/<id>/ |
| PUT | /api/enrollments/<id>/ |
| DELETE | /api/enrollments/<id>/ |

---

## Search Examples

Students

```
GET /api/students/?search=Rahul
```

Courses

```
GET /api/courses/?search=Python
```

Enrollments

```
GET /api/enrollments/?search=Database
```

---

## Filter Examples

Students

```
GET /api/students/?gender=Male
```

Courses

```
GET /api/courses/?semester=3
```

Enrollments

```
GET /api/enrollments/?grade=A
```

---

## Ordering Examples

Students

```
GET /api/students/?ordering=first_name
```

Descending

```
GET /api/students/?ordering=-created_at
```

Courses

```
GET /api/courses/?ordering=credits
```

Enrollments

```
GET /api/enrollments/?ordering=-enrollment_date
```

---

## Pagination

```
GET /api/students/?page=2
```

Default page size

```
5
```

---

## Student JSON

```json
{
    "first_name": "Rahul",
    "last_name": "Sharma",
    "email": "rahul@gmail.com",
    "phone": "9876543210",
    "date_of_birth": "2003-08-15",
    "gender": "Male",
    "address": "Kolkata"
}
```

---

## Course JSON

```json
{
    "course_name": "Database Management System",
    "course_code": "CS301",
    "credits": 4,
    "semester": 3
}
```

---

## Enrollment JSON

```json
{
    "student": 1,
    "course": 1,
    "grade": "A"
}
```

---

## HTTP Status Codes

| Status Code | Description |
|--------------|-------------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |

---

## Author

Your Name