from fastapi import FastAPI, Response, Form
from datetime import date
from jinja2 import Environment, FileSystemLoader
import pymysql
import os

app = FastAPI()

# Database connectivity
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="library"
    )

# Jinja2 template
env = Environment(
    loader=FileSystemLoader("templates")
)


# VIEW BOOKS - HOME PAGE
@app.get("/")
def home():

    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT * FROM books")
    data = cur.fetchall()

    cur.close()
    con.close()

    template = env.get_template("index.html")

    return Response(
        content=template.render(books=data),
        media_type="text/html"
    )


# ADD BOOK
@app.post("/addbook")
def add_book(
    book_name: str = Form(...),
    author: str = Form(...),
    category: str = Form(...),
    price: float = Form(...),
    quantity: int = Form(...),
    published_date: date = Form(...)
):

    con = get_connection()
    cur = con.cursor()

    sql = """INSERT INTO books
    (book_name, author, category, price, quantity, published_date)
    VALUES (%s,%s,%s,%s,%s,%s)"""

    cur.execute(sql, (
        book_name, author, category,
        price, quantity, published_date
    ))

    con.commit()

    cur.close()
    con.close()

    return home()


# UPDATE PAGE
@app.get("/editbook/{bid}")
def edit_book(bid: int):

    con = get_connection()
    cur = con.cursor()

    cur.execute(
        "SELECT * FROM books WHERE book_id=%s",
        (bid,)
    )

    data = cur.fetchone()

    cur.close()
    con.close()

    if data is None:
        return Response("Book not found", status_code=404)

    template = env.get_template("edit.html")

    return Response(
        content=template.render(book=data),
        media_type="text/html"
    )


# UPDATE BOOK
@app.post("/updatebook/{bid}")
def update_book(
    bid: int,
    book_name: str = Form(...),
    author: str = Form(...),
    category: str = Form(...),
    price: float = Form(...),
    quantity: int = Form(...),
    published_date: date = Form(...)
):

    con = get_connection()
    cur = con.cursor()

    sql = """UPDATE books SET
    book_name=%s,
    author=%s,
    category=%s,
    price=%s,
    quantity=%s,
    published_date=%s
    WHERE book_id=%s"""

    cur.execute(sql, (
        book_name, author, category,
        price, quantity, published_date, bid
    ))

    con.commit()

    cur.close()
    con.close()

    return home()


# DELETE BOOK
@app.post("/deletebook/{bid}")
def delete_book(bid: int):

    con = get_connection()
    cur = con.cursor()

    cur.execute(
        "DELETE FROM books WHERE book_id=%s",
        (bid,)
    )

    con.commit()

    cur.close()
    con.close()

    return home()
