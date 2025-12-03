import mysql.connector
import pandas as pd

def get_available_taxis():
    conn = connect_to_database()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT taxi_id, latitude, longitude, fare FROM taxis WHERE availability = TRUE")
        taxis = cursor.fetchall()
        
        # Convert to DataFrame for easy viewing
        df = pd.DataFrame(taxis, columns=['taxi_id', 'latitude', 'longitude', 'fare'])
        print("📊 Available Taxis:")
        print(df)
        print(f"Total available taxis: {len(df)}")
        
        return df
        
    except Exception as e:
        print(f"❌ Query error: {e}")
        return None
    finally:
        conn.close()

# Copy your connect_to_database function from previous file
def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='taxi_allocation',
            user='root',
            password='Theeranju747'  # Keep your working password
        )
        if connection.is_connected():
            return connection
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return None

# Run it!
if __name__ == "__main__":
    get_available_taxis()
