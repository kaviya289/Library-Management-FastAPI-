
import pymysql
import os

def get_connection():
    con = pymysql.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="library"
    )
    return con
