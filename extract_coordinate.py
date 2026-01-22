import pandas as pd
import json
from shapely.geometry import shape

# Load the data
filtered_data = pd.read_csv('list_gare_voyageurs_filtered.csv', sep=';')

# Parse Geo Shape to extract coordinates
def extract_coordinates(geo_shape_str):
    try:
        geo_json = json.loads(geo_shape_str)
        geom = shape(geo_json)  # Convert to Shapely geometry
        if geom.geom_type == "Point":  # For point geometries
            return geom.x, geom.y
    except:
        return None, None

# Add latitude and longitude columns
filtered_data[['lon', 'lat']] = filtered_data['Geo Shape'].apply(
    lambda x: pd.Series(extract_coordinates(x))
)


