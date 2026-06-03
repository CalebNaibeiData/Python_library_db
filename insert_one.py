from db import get_db_connection

con = get_db_connection() 

# creating cursor
cur = con.cursor()

# insert book into database
cur.execute('''
    INSERT INTO books (title, author, genre, year_published)
    VALUES (%s, %s, %s, %s)
''', ("Things Fall Apart", "Chinua Achebe", "Fiction", 1960))

# save changes permanently in database
con.commit()
print("Book inserted successfully")

# closing cursor
cur.close()
# closing connection
con.close()