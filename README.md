# FastAPI Bookstore API

## Overview

FastAPI Bookstore API is a backend application developed using FastAPI that provides CRUD operations for managing books. The project demonstrates REST API development, request validation, exception handling, query parameters, and API documentation using Swagger UI.

---

## Features

### CRUD Operations

* Create a new book
* Retrieve all books
* Retrieve a specific book by ID
* Update book information
* Delete books

### Validation

* Request body validation using Pydantic
* Automatic type checking
* Structured request schemas

### Error Handling

* HTTPException for invalid requests
* Proper HTTP status codes

### Search Functionality

* Search books using query parameters
* Limit search results

### API Documentation

* Interactive Swagger UI
* Automatic OpenAPI schema generation

### CORS Configuration

* Supports frontend-backend communication

---

## Technologies Used

* Python
* FastAPI
* Uvicorn
* Pydantic

---

## API Endpoints

### Home

```http
GET /
```

Returns welcome message.

---

### Get All Books

```http
GET /books
```

Returns all books.

---

### Get Book By ID

```http
GET /books/{book_id}
```

Returns a specific book.

---

### Create Book

```http
POST /books
```

Request Body:

```json
{
  "title": "Machine Learning",
  "author": "Andrew Ng",
  "price": 799
}
```

---

### Update Book

```http
PUT /books/{book_id}
```

Updates an existing book.

---

### Delete Book

```http
DELETE /books/{book_id}
```

Deletes a book.

---

### Search Books

```http
GET /search?q=python&limit=5
```

Searches books by title.

---

## Project Structure

```text
fastapi-bookstore-api/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Suhahhh/fastapi-bookstore-api.git
```

### Navigate to Project

```bash
cd fastapi-bookstore-api
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install fastapi uvicorn
```

### Run Server

```bash
uvicorn main:app --reload
```

---

## Swagger Documentation

After running the server:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to test all endpoints.

---

## Concepts Demonstrated

### FastAPI Fundamentals

* FastAPI application setup
* Route creation
* Request handling

### REST API Concepts

* GET
* POST
* PUT
* DELETE

### Validation

* Pydantic Models
* Request Body Validation

### Parameters

* Path Parameters
* Query Parameters

### Error Handling

* HTTPException
* Status Codes

### Backend Development

* JSON Responses
* API Documentation
* CORS Configuration

---

## Learning Outcomes

This project demonstrates how to design and build a RESTful API using FastAPI, implement CRUD functionality, validate incoming requests, handle errors gracefully, and document APIs using Swagger.

---

## Author

Fathima Suha

GitHub: https://github.com/Suhahhh
