import mysql.connector
import os

db=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="mk_python"
)
    
cursor=db.cursor()
sql="INSERT INTO nilai(nama,nim,niali,alamat) VALUES('Barto','D0227856',87,'Simungun')"
cursor.execute(sql)
db.commit()