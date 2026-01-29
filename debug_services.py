import requests

def check_services():
    url = "https://gpcrdb.org/services/"
    try:
        r = requests.get(url)
        print(f"Status: {r.status_code}")
        print(r.text[:500])
    except Exception as e:
        print(e)

if __name__ == "__main__":
    check_services()
