from dotenv import load_dotenv
from db import get_db_connection

load_dotenv()

con = get_db_connection()
 
# cursor
cursor = con.cursor()
 
# fetch all books
cursor.execute("SELECT id, title, author FROM books")
 
rows = cursor.fetchall()

print("Books foung in the library: {len(rows)}")
for row in rows:
    print(f"ID: {row[0]}, Author: {row[1]} - year: {row[2]}")
 
cursor.close()
con.close()