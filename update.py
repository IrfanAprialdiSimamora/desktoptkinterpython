import mysql.connector
import os

db=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="mk_python"
)
   
cursor=db.cursor()
sql="UPDATE nilai SET alamat='Argentina' WHERE no=3"
cursor.execute(sql)
db.commit()


