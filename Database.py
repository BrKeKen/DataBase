import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute(
    """
    Create table users(
        id integer Primary Key,
        name Text not null
        )
        """
)

conn.commit()
conn.close()