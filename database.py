import mysql.connector
def connect_db():
    conn = mysql.connector.connect(
      host="localhost",
      user="root",
      password="root",
      database="attendance_db"
)
    return conn
