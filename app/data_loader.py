import mysql.connector
import os

class DataLoader:
    def __init__(self):
        self.config = {
            'host': os.getenv("MYSQL_HOST", "localhost"),
            'user': os.getenv("MYSQL_USER", "root"),
            'password': os.getenv("MYSQL_PASSWORD", ""),
            'database': os.getenv("MYSQL_DATABASE", "test_db")
        }

    def get_data(self):
        conn = mysql.connector.connect(**self.config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM data")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result
