
import requests 
import pandas as pd
from io import StringIO

url = "https://raw.githubusercontent.com/JenniferSathish/CST1510/main/Week%2006%20-%20Pandas/LAB/records_sample.csv"
response = requests.get(url, timeout=10)
print(response.status_code)
print(response.text[:100])
print(len(response.text))

df = pd.read_csv(StringIO(response.text))
print(df.head())
print(len(df), "rows")










import kagglehub
import pandas as pd
import os

# Step 1: Download the dataset (uses your token automatically)
path = kagglehub.dataset_download("uciml/iris")
print("Path to dataset files:", path)

# Step 2: See which files were downloaded
print(os.listdir(path))

# Step 3: It's now a CSV on disk, so load it normally
df = pd.read_csv(os.path.join(path, "Iris.csv"))
print(df.head())





#https://github.com/JenniferSathish/CST1510.git
#https://raw.githubusercontent.com/JenniferSathish/CST1510/main/Week%2006%20-%20Pandas/LAB/records_sample.csv
