from db import get_db_connection

con = get_db_connection() 
# creating cursor

cur = con.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS books (
            id SERIAL PRIMARY KEY,
            title VARCHAR(200) NOT NULL,
            author VARCHAR(100) NOT NULL,
            genre VARCHAR(100) NOT NULL,
            year_published INT)
''')

# commiting changes
con.commit()
print("Table books created successfully")

# closing cursor
cur.close()
# closing connection
con.close()
