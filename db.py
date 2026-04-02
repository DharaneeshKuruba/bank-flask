import mysql.connector
import os
import time

def get_connection():
    while True:
        try:
            return mysql.connector.connect(
                host=os.getenv("MYSQL_HOST"),
                user="root",
                password=os.getenv("MYSQL_PASSWORD"),
                database=os.getenv("MYSQL_DATABASE")
            )
        except:
            print("Waiting for MySQL...")
            time.sleep(3)