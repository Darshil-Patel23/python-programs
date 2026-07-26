"""
Practical 35 : MySQL Create Database Table and Insert Records
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
import mysql.connector

# Create the sycait database, the book table, and insert 5 records.
connection = mysql.connector.connect(
    host="localhost",
    user="YOUR_DB_USER",
    password="YOUR_DB_PASSWORD"
)
cursor = connection.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS sycait")
cursor.execute("USE sycait")
cursor.execute("""
    CREATE TABLE IF NOT EXISTS book (
        book_id INT PRIMARY KEY,
        title VARCHAR(50),
        author VARCHAR(40),
        price DECIMAL(7, 2)
    )
""")

records = [
    (1, "Python Basics", "R. Sharma", 350.00),
    (2, "Learning SQL", "A. Mehta", 420.00),
    (3, "Data Structures", "K. Patel", 500.00),
    (4, "Web Development", "S. Joshi", 390.00),
    (5, "Machine Learning", "P. Desai", 650.00),
]
cursor.executemany("INSERT INTO book VALUES (%s, %s, %s, %s)", records)
connection.commit()
print(cursor.rowcount, "records inserted into book table.")

cursor.close()
connection.close()
