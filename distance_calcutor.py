from geo_utils import pk_to_km, extract_coordinates
from math import radians, sin, cos, sqrt, atan2

# Haversine formula
def haversine(lat1, lon1, lat2, lon2):
    """Calculate the Haversine distance in kilometers."""
    R = 6371
    d_lat = radians(lat2 - lat1)
    d_lon = radians(lon2 - lon1)
    a = sin(d_lat / 2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(d_lon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

def calculate_distances_and_times(data, speed_kmh=200):
    """Add distance and travel time to the dataset."""
    distances = []
    travel_times = []

    for i, row in data.iterrows():
        if i == 0:
            distances.append(0)
            travel_times.append(0)
            continue

        # Distance via PK
        pk_start_km = pk_to_km(data.iloc[i - 1]['PK'])
        pk_end_km = pk_to_km(row['PK'])
        distance_via_pk = abs(pk_end_km - pk_start_km) if pk_start_km and pk_end_km else None

        # Distance via Geo Coordinates
        lon1, lat1 = data.iloc[i - 1][['lon', 'lat']]
        lon2, lat2 = row[['lon', 'lat']]
        distance_via_geo = haversine(lat1, lon1, lat2, lon2) if None not in (lon1, lat1, lon2, lat2) else None

        # Final distance
        final_distance = distance_via_pk if distance_via_pk else distance_via_geo
        distances.append(final_distance)

        # Travel time
        travel_times.append(final_distance / speed_kmh if final_distance else None)

    data['Distance_km'] = distances
    data['Travel_time_h'] = travel_times
    return data
