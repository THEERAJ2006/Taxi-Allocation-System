import mysql.connector
import pandas as pd
import math

# Haversine distance function (built-in, no separate file needed)
def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0  # Earth radius in km
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='taxi_allocation',
            user='root',
            password='Theeranju747'  # Update with your password
        )
        return connection
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return None

def allocate_nearest_taxi(passenger_lat, passenger_lon):
    conn = connect_to_database()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor()
        
        # Get available taxis
        cursor.execute("SELECT taxi_id, latitude, longitude, fare FROM taxis WHERE availability = TRUE")
        taxis = cursor.fetchall()
        
        if not taxis:
            print("❌ No available taxis!")
            return None
        
        # Calculate distances & find nearest
        taxi_distances = []
        for taxi_id, lat, lon, fare in taxis:
            distance = haversine(passenger_lat, passenger_lon, lat, lon)
            taxi_distances.append({
                'taxi_id': taxi_id, 'lat': lat, 'lon': lon, 
                'fare': fare, 'distance_km': distance
            })
        
        # Sort by distance
        taxi_distances.sort(key=lambda x: x['distance_km'])
        nearest_taxi = taxi_distances[0]
        
        # Update database
        cursor.execute("UPDATE taxis SET availability = FALSE WHERE taxi_id = %s", (nearest_taxi['taxi_id'],))
        conn.commit()
        
        print(f"✅ Taxi allocated!")
        print(f"Taxi ID: {nearest_taxi['taxi_id']}")
        print(f"Distance: {nearest_taxi['distance_km']:.2f} km")
        print(f"Fare: ₹{nearest_taxi['fare']}")
        
        return nearest_taxi
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None
    finally:
        conn.close()

# Test it!
if __name__ == "__main__":
    passenger_lat, passenger_lon = 12.9611, 77.6387  # Bangalore Airport
    allocate_nearest_taxi(passenger_lat, passenger_lon)
# RESET FUNCTION - Add taxis back to available (for testing)
def reset_taxis():
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE taxis SET availability = TRUE")
        conn.commit()
        conn.close()
        print("🔄 All taxis reset to available!")

# Multiple passengers test
def test_multiple_passengers():
    reset_taxis()  # Reset first
    passengers = [
        (12.9611, 77.6387, "Airport Passenger"),
        (12.9279, 77.6271, "City Center Passenger")
    ]
    
    for lat, lon, name in passengers:
        print(f"\n👤 {name}:")
        allocate_nearest_taxi(lat, lon)

# Run multiple test
if __name__ == "__main__":
    test_multiple_passengers()
