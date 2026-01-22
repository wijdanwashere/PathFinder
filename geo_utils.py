import json
from shapely.geometry import shape

def extract_coordinates(geo_shape_str):
    """Extract coordinates (lon, lat) from Geo Shape."""
    try:
        geo_json = json.loads(geo_shape_str)
        geom = shape(geo_json)
        if geom.geom_type == "Point":
            return geom.x, geom.y
    except:
        return None, None

def pk_to_km(pk):
    """Convert PK format (e.g., '244+100') to kilometers as a float."""
    try:
        km, m = pk.split("+")
        return int(km) + int(m) / 1000  # Convert meters to kilometers
    except ValueError:
        return None  # Handle invalid or missing PK values
