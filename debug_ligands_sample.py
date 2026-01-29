import requests
import json

def check_ligands():
    url = "https://gpcrdb.org/services/ligands/5ht1a_human/"
    try:
        r = requests.get(url)
        data = r.json()
        print(f"Count: {len(data)}")
        if len(data) > 0:
            print(f"Sample: {data[0]}")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    check_ligands()
