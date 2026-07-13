import pymysql

conn = pymysql.connect(
    host="localhost",
    user="TasteGo_user",
    password="TasteGo",
    database="tastego_db"
)

print("Connected successfully!")
conn.close()