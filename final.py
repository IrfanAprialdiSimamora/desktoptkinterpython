import mysql.connector
import os

db=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
)

cursor=db.cursor()
sql="CREATE DATABASE phython"
cursor.execute(sql)
