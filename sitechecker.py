import mysql.connector
from datetime import datetime
import requests
import time

# Establish connection
conn = mysql.connector.connect(
    host="",       # or your DB server IP
    user="",     #DB username
    password="",    #DB Password
    database=""    #DB Name
)
# Create the cursor & the query
cursor = conn.cursor()
query = "SELECT namehosts FROM hosts"

# Get the results at the beginning of the program & Fetch all results
cursor.execute(query)
results = cursor.fetchall()

while True:
    for row in results:
        host = row[0]
        if not host.startswith("https://" ) and not host.startswith("http://"):
            host = "https://" + row[0]
        print("\n-----------------------------------------------------\n")
        print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"WEBSITE: {host}")
        try:
            response = requests.get(host)
            print(f"RESPONSE CODE : {response.status_code}")
            if response.status_code == 200:
                print(f"{host} is UP \U0001F680")
            else:
                print(f"{host} returned status {response.status_code}")
        except requests.exceptions.RequestException:
            print(f"{host} is DOWN \U0001F92C")
    time.sleep(60)  # check every 60 seconds
