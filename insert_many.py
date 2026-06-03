from db import get_db_connection

con = get_db_connection() 
# creating cursor
cur = con.cursor() 
# insert multiple books into database
books = [
    ("The River and the Source", "Margaret Ogola", "Fiction", 1990),
    ("A Grain of Wheat", "Ngugi wa Thiong'o", "Fiction", 1967),
    ("Half of a Yellow Sun", "Chimamanda Ngozi Adichie", "Fiction", 2006),
    ("weep Not, Child", "Ngugi wa Thiong'o", "Fiction", 1964)
]

cur.executemany('''
    INSERT INTO books (title, author, genre, year_published)
    VALUES (%s, %s, %s, %s)
''', books)

# save changes permanently in database
con.commit()
print("Books inserted successfully")

# closing cursor
cur.close()
# closing connection
con.close()