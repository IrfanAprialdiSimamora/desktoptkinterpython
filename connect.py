import mysql.connector

db = mysql.connector.connect(
  host="localhost",
  user="root",
  passwd="",
  database="bmi"
)

cursor = db.cursor()
sql = "SELECT * FROM tabelbmi"
cursor.execute(sql)

results = cursor.fetchall()

for data in results:
  print(data)