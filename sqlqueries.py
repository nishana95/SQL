import mysql.connector
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sql_1224#",
    database="database1"
)

cursor = connection.cursor()
# cursor.execute("CREATE TABLE Students (Id INT AUTO_INCREMENT PRIMARY KEY, Name VARCHAR(100), Age INT)")
# cursor.execute("INSERT INTO Students (Name, Age) VALUES ('Alice', 22)")
# connection.commit()

# cursor.execute("SELECT * FROM Students")
# for  row in cursor.fetchall():
#     print(row)

cursor.close()
connection.close()
