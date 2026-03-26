import sqlite3
import pandas as pd



conn = sqlite3.connect('library.sqlite')
print("Database Connect")

conn.execute("""
CREATE TABLE IF NOT EXISTS BOOKS (
    ID INTEGER PRIMARY KEY ,
    TITLE TEXT NOT NULL,
    AUTHOR TEXT NOT NULL,
    PRICE REAL,
    YEAR INTEGER
)
""")

print("TABLE CREATED")


conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('PYTHON BASICS','JHON DOE',200,2021)")
conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('MY CAREER','BILLIE EILISH',1500,2027)")
conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('PHYSICS' ,'PEWDI PIE',500,2026)")
conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('BIO' ,'ARIJIT',900,2002)")
conn.commit()

print("data inserted")

expensive = pd.read_sql("SELECT * FROM BOOKS WHERE PRICE > 500",conn)
print("\nBooks with price > 500:")
print(expensive)

sorted_data = pd.read_sql("SELECT * FROM BOOKS ORDER BY PRICE DESC",conn)
print("\nsorted by price")
print(sorted_data)