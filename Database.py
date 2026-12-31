import sqlite3
import tkinter as tk

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute(
    """
    Create table if not exists users(
        id integer Primary Key autoincrement,
        name text,
        age text,
        password text
        )
        """
)

conn.commit()

root = tk.Tk () #window creation
root.geometry("500x400")
root.title("My Registration")

conn.close()
root.mainloop()