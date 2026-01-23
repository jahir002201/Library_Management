# 📚 Library Management System API

A RESTful Library Management System API built with **Django REST Framework**.  
This project supports managing books, authors, members, and borrowing records with **JWT authentication**, **role-based permissions**, and **Swagger API documentation**.

---

## 🚀 Features

- CRUD operations for Books & Authors
- Member management
- Borrow & return books
- Book availability tracking
- JWT Authentication (Djoser + Simple JWT)
- Role-based permissions:
  - **Librarian**: Full access
  - **Member**: Read-only + borrow/return
- Interactive API Documentation (Swagger & ReDoc)

---

## 🛠️ Tech Stack

- Python
- Django
- Django REST Framework
- Djoser
- Simple JWT
- drf-yasg (Swagger)

---

## 🔐 Authentication Endpoints

| Method | Endpoint | Description |
|------|--------|------------|
| POST | `/auth/users/` | Register user |
| POST | `/auth/jwt/create/` | Login (JWT) |
| POST | `/auth/jwt/refresh/` | Refresh token |
| POST | `/auth/jwt/verify/` | Verify token |

---

## 📦 API Endpoints

### Authors
- `GET /api/v1/authors/`
- `GET /api/v1/authors/<id>/`
- `POST /api/v1/authors/`

### Books
- `GET /api/v1/books/`
- `GET /api/v1/books/<id>/`
- `POST /api/v1/books/` (Librarian only)
- `PUT /api/v1/books/<id>/` (Librarian only)
- `DELETE /api/v1/books/<id>/` (Librarian only)

### Members
- `GET /api/v1/members/`
- `POST /api/v1/members/`

### Borrowing
- `GET /api/v1/borrow-records/`
- `POST /api/v1/borrow-records/borrow/`
- `POST /api/v1/borrow-records/return_book/`

---

## 🧑‍💼 User Roles

| Role | Permissions |
|----|-----------|
| Librarian | Full access |
| Member | View books, borrow & return |

> Librarian is identified by `is_staff=True`

---

## 📘 API Documentation

- Swagger UI: `/swagger/`
- ReDoc UI: `/redoc/`

---