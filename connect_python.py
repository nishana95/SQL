import mysql.connector
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sql_1224#",
    database="database1"
)
if connection.is_connected():
    print("Connection successful!")
else:
    print("Connection failed.")


