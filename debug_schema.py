import requests

def check_schema():
    urls = [
        "https://gpcrdb.org/services/schema",
        "https://gpcrdb.org/services/swagger.json",
        "https://gpcrdb.org/services/?format=openapi",
        "https://gpcrdb.org/services/?format=json"
    ]
    for u in urls:
        print(f"Checking {u}")
        try:
            r = requests.get(u)
            if r.status_code == 200:
                print("Success")
                print(r.text[:200])
                if "paths" in r.text or "swagger" in r.text:
                    with open("download/schema.json", "w") as f:
                        f.write(r.text)
                    break
        except Exception as e:
            print(e)

if __name__ == "__main__":
    check_schema()
