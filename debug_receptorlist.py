import requests
import json

def check_receptorlist():
    url = "https://gpcrdb.org/services/receptorlist/"
    try:
        r = requests.get(url)
        data = r.json()
        print(f"Count: {len(data)}")
        print(f"Sample: {data[0]}")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    check_receptorlist()
