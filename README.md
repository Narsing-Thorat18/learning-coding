

# PROJECT NAME:🎬 Movie Ticket Booking System (FastAPI)

## 📌 Project Overview

This project is a backend application built using FastAPI that allows users to view movies, search for movies, and book tickets. It demonstrates REST API development with CRUD operations, validation, and structured routing.

---

## 🚀 Features

* View all movies
* Search movies by keyword
* Filter movies by rating
* Add new movies
* Update movie details
* Delete movies
* Book movie tickets
* Pagination support

---

## 🛠️ Technologies Used

* Python
* FastAPI
* Uvicorn
* Pydantic

---

## 📂 Project Structure

movie_booking/
│── main.py
│── requirements.txt
│── README.txt
│── **pycache**/

---

## ⚙️ Installation Steps

1. Clone the repository:
   git clone <your-repository-link>
   cd movie_booking

2. Create virtual environment:
   python -m venv venv

3. Activate virtual environment:
   Windows:
   venv\Scripts\activate

4. Install dependencies:
   pip install -r requirements.txt

---

## ▶️ Run the Application

uvicorn main:app --reload

---

## 🌐 Access the API

Open in browser:

Home:
[http://127.0.0.1:8000](http://127.0.0.1:8000)

Swagger UI (API Testing):
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔗 API Endpoints

GET /movies
→ Get all movies

POST /movies
→ Add new movie

PUT /movies/{id}
→ Update movie

DELETE /movies/{id}
→ Delete movie

GET /movies/search?keyword=avengers&min_rating=7
→ Search movies

POST /book
→ Book movie ticket

---

## 📊 Sample Data

{
"id": 1,
"name": "Avengers",
"genre": "Action",
"rating": 8.5
}

---

## 📚 Learning Outcomes

* Learned FastAPI framework
* Implemented CRUD operations
* Used Pydantic for validation
* Tested APIs using Swagger UI
* Understood backend project structure

---

## 🔮 Future Enhancements

* User authentication (JWT)
* Database integration (MySQL/PostgreSQL)
* Payment gateway integration
* Seat selection system


## 👨‍💻 AUTHOR : NARSING THORAT
