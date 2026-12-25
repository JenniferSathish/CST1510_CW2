
from pathlib import Path

import pandas as pd
import requests

#loads HTTP data libraries and define the USGS GeoJSON endpoint and query parameters.
URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"
PARAMS = {"format": "geojson", "minmagnitude": 2.5, "limit": 500, "orderby": "time"}
RECORDS_KEY = "features"          

RENAME = {                        
    "properties_mag": "mag",
    "properties_place": "place",
    "properties_time": "time",
    "properties_magType": "mag_type",
    "properties_sig": "significance",
    "properties_tsunami": "tsunami",
}
KEEP = ["time", "place", "mag", "mag_type", "depth_km", "significance", "tsunami"]   
MUST_HAVE = ["mag"]               

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


#requests earthquake data with error handling so network failures don't crash the script
def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()          # turns 404, 500 ... into an error
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


#flattens nested JSON, extract depth_km, format timestamps, drop missing magnitudes, and save DATA/raw.csv
def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")      # nested {"a": {"b": 1}} becomes column a_b


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)

    # Earthquakes only: the coordinates arrive as a list [longitude, latitude, depth]
    df["depth_km"] = df["geometry_coordinates"].apply(lambda coords: coords[2])
    df["time"] = pd.to_datetime(df["time"], unit="ms").dt.strftime("%Y-%m-%d %H:%M:%S")

    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)


#check our data in the raw.csv file in the data folder created
"""
df = pd.read_csv(RAW_FILE)

numbers = df.select_dtypes("number").columns.tolist()
texts = df.select_dtypes(exclude="number").columns.tolist()
good_names = all(c.islower() and " " not in c and "." not in c for c in df.columns)

print("DATA/raw.csv exists:", RAW_FILE.exists())
print(f"Row count ({len(df)} >= 50):", len(df) >= 50)
print("Number columns:", numbers)
print("Text columns:", texts)
print(f"Column count ({df.shape[1]} <= 12):", df.shape[1] <= 12)
print("Good column names:", good_names)
print(df.head())

"""