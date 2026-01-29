import requests
import json
import os

def check_endpoints():
    endpoints = [
        "https://gpcrdb.org/services/ligand/",
        "https://gpcrdb.org/services/ligands/",
        "https://gpcrdb.org/services/ligand/list/", # Trailing slash might matter
        "https://gpcrdb.org/services/ligand/all/",
        "https://gpcrdb.org/services/structure/",
        "https://gpcrdb.org/services/protein/", # This worked before? No, I didn't verify it worked, I just wrote code.
    ]
    
    for url in endpoints:
        try:
            print(f"Checking {url}...")
            response = requests.get(url, timeout=10)
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                try:
                    data = response.json()
                    # print(f"Sample: {str(data)[:100]}")
                    print(f"Success! returned json type: {type(data)}")
                    if isinstance(data, list):
                        print(f"Count: {len(data)}")
                except:
                    print("Not JSON")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    check_endpoints()
