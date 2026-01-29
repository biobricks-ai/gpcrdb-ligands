import requests
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch_url(url, session):
    try:
        response = session.get(url, timeout=30)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def download_data():
    os.makedirs("download/receptors", exist_ok=True)
    
    session = requests.Session()
    
    # 1. Download Receptor List
    print("Downloading receptor list...")
    # Using the debugged endpoint
    url = "https://gpcrdb.org/services/receptorlist/"
    receptors = fetch_url(url, session)
    
    if not receptors:
        print("Failed to download receptor list.")
        return

    with open("download/receptor_list.json", "w") as f:
        json.dump(receptors, f, indent=2)
    
    print(f"Total receptors: {len(receptors)}")
    
    # Filter for interesting ones or just do all? 
    # Let's do all, but prioritize Human.
    # We will save individual files to download/receptors/{entry_name}.json
    
    tasks = []
    # Sort receptors so Human comes first (optional, but good for progress)
    receptors.sort(key=lambda x: (x.get('species') != 'Homo sapiens', x.get('entry_name')))
    
    # We can use a thread pool
    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_entry = {}
        for r in receptors:
            entry_name = r['entry_name']
            file_path = f"download/receptors/{entry_name}.json"
            
            if os.path.exists(file_path):
                # Skip if already downloaded (allows resume)
                continue
                
            url = f"https://gpcrdb.org/services/ligands/{entry_name}/"
            future = executor.submit(fetch_url, url, session)
            future_to_entry[future] = entry_name
            
        print(f"submitted {len(future_to_entry)} tasks")
        
        count = 0
        total = len(future_to_entry)
        for future in as_completed(future_to_entry):
            entry_name = future_to_entry[future]
            try:
                data = future.result()
                if data is not None:
                    # Only save if data exists
                    with open(f"download/receptors/{entry_name}.json", "w") as f:
                        json.dump(data, f)
                else:
                    # Write empty list or mark as failed?
                    # If 404 or error, maybe no ligands.
                    # We can write an empty list to avoid re-fetching
                    with open(f"download/receptors/{entry_name}.json", "w") as f:
                        json.dump([], f)
            except Exception as exc:
                print(f"{entry_name} generated an exception: {exc}")
            
            count += 1
            if count % 100 == 0:
                print(f"Processed {count}/{total}")

    print("Download complete.")

if __name__ == "__main__":
    download_data()
