from db import get_db_connection

con = get_db_connection() 
cursor = con.cursor()

book = 2
cursor.execute(
    "SELECT id, title, author, year_published FROM books WHERE id = %s",
    (book,)
)

row = cursor.fetchone()

if row:
    print(f"ID: {row[0]}, Author: {row[2]} - year: {row[3]}")
else:
    print(f"No book found with id {book}")

cursor.close()
con.close()