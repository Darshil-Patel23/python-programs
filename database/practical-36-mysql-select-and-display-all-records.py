"""
Practical 36 : MySQL Select and Display All Records
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="YOUR_DB_USER",
    password="YOUR_DB_PASSWORD",
    database="sycait"
)
cursor = connection.cursor()

cursor.execute("SELECT * FROM book")
print("Book ID | Title              | Author      | Price")
print("-" * 55)
for (book_id, title, author, price) in cursor.fetchall():
    print(f"{book_id:7} | {title:18} | {author:11} | {price}")

cursor.close()
connection.close()
