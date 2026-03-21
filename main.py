from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

# dummy DATABASE
movies = [
    {"id": 1, "name": "Avengers", "genre": "Action", "rating": 8.5},
    {"id": 2, "name": "Pushpa", "genre": "Drama", "rating": 7.8},
    {"id": 3, "name": "Balveer", "genre": "magic. ", "rating": 9.0},
    {"id": 4, "name": "KGF", "genre": "Action", "rating": 8.2},
    {"id": 5, "name": "3 Idiots", "genre": "Comedy", "rating": 8.9}
]

bookings = [
    {"id": 1, "user_name": "Sai", "movie_id": 1, "tickets": 2},
    {"id": 2, "user_name": "Vishwajeet", "movie_id": 3, "tickets": 1}
]

movie_id_counter = 6
booking_id_counter = 3



# SCHEMAS
class Movie(BaseModel):
    name: str = Field(..., min_length=2)
    genre: str
    rating: float

class Booking(BaseModel):
    user_name: str
    movie_id: int
    tickets: int = Field(..., gt=0)

#  HELPER FUNCTIONS 
def find_movie(movie_id: int):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie
    return None

def find_booking(booking_id: int):
    for booking in bookings:
        if booking["id"] == booking_id:
            return booking
    return None

#  GET APIs 
@app.get("/")
def home():
    return {"message": "Movie Ticket Booking API"}

@app.get("/movies")
def get_movies():
    return movies

@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    movie = find_movie(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

#CREATE MOVIE
@app.post("/movies", status_code=201)
def add_movie(movie: Movie):
    global movie_id_counter

    new_movie = {
        "id": movie_id_counter,
        "name": movie.name,
        "genre": movie.genre,
        "rating": movie.rating
    }

    movies.append(new_movie)
    movie_id_counter += 1

    return new_movie






#UPDATE
@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, updated: Movie):
    movie = find_movie(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    movie["name"] = updated.name
    movie["genre"] = updated.genre
    movie["rating"] = updated.rating

    return movie




#  DELETE
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    movie = find_movie(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    movies.remove(movie)
    return {"message": "Movie deleted"}





# BOOK TICKET
@app.post("/book", status_code=201)
def book_ticket(booking: Booking):
    global booking_id_counter

    movie = find_movie(booking.movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    new_booking = {
        "id": booking_id_counter,
        "user_name": booking.user_name,
        "movie_id": booking.movie_id,
        "tickets": booking.tickets
    }

    bookings.append(new_booking)
    booking_id_counter += 1

    return {"message": "Booked successfully", "booking": new_booking}

#  VIEW BOOKINGS 
@app.get("/bookings")
def get_bookings():
    return bookings

# CANCEL BOOKING 
@app.delete("/cancel/{booking_id}")
def cancel_booking(booking_id: int):
    booking = find_booking(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    bookings.remove(booking)
    return {"message": "Booking cancelled"}

#  SEARCH + PAGINATION 
@app.get("/movies/search")
def search_movies(
    keyword: Optional[str] = None,
    min_rating: Optional[float] = None,
    page: int = 1,
    limit: int = 5
):
    results = movies

    if keyword:
        results = [m for m in results if keyword.lower() in m["name"].lower()]

    if min_rating is not None:
        results = [m for m in results if m["rating"] >= min_rating]

    start = (page - 1) * limit
    end = start + limit

    return {
        "total": len(results),
        "data": results[start:end]
    }