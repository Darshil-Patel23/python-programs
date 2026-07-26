"""
Practical 37 : MySQL Update a Record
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

cursor.execute("UPDATE book SET price = %s WHERE book_id = %s", (475.00, 2))
connection.commit()
print(cursor.rowcount, "record updated in book table.")

cursor.close()
connection.close()
