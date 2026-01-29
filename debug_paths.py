import json

def list_ligand_paths():
    try:
        with open("download/schema.json", "r") as f:
            schema = json.load(f)
        
        paths = schema.get("paths", {})
        for path in paths:
            if "ligand" in path:
                print(path)
    except Exception as e:
        print(e)

if __name__ == "__main__":
    list_ligand_paths()
