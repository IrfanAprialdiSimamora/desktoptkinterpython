import mysql.connector
import os

db=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="mk_python"
)
   
cursor=db.cursor()
sql="DELETE from nilai WHERE no=1"
cursor.execute(sql)
db.commit()


