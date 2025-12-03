import mysql.connector
from mysql.connector import Error

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='taxi_allocation',
            user='root',
            password='Theeranju747'  # ← CHANGE THIS
        )
        if connection.is_connected():
            print("✅ Successfully connected to MySQL database")
            return connection
    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        return None

# Test connection
if __name__ == "__main__":
    conn = connect_to_database()
    if conn:
        conn.close()
        print("✅ Connection closed successfully")
