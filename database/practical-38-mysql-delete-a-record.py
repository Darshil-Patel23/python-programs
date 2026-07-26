"""
Practical 38 : MySQL Delete a Record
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

cursor.execute("DELETE FROM book WHERE book_id = %s", (5,))
connection.commit()
print(cursor.rowcount, "record deleted from book table.")

cursor.close()
connection.close()
