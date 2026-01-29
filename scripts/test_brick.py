import os
import json
import pandas as pd
import pyarrow.parquet as pq

def test_brick():
    print("Testing brick structure...")
    
    # Check directories
    assert os.path.exists(".bb"), ".bb directory missing"
    assert os.path.exists("brick"), "brick directory missing"
    
    # Check metadata
    print("Checking metadata...")
    assert os.path.exists(".bb/brick.jsonld"), "brick.jsonld missing"
    with open(".bb/brick.jsonld") as f:
        json.load(f)
        
    assert os.path.exists(".bb/provenance.jsonld"), "provenance.jsonld missing"
    with open(".bb/provenance.jsonld") as f:
        json.load(f)
        
    assert os.path.exists(".bb/datapackage.json"), "datapackage.json missing"
    with open(".bb/datapackage.json") as f:
        json.load(f)
        
    # Check data
    print("Checking data...")
    assert os.path.exists("brick/data.parquet"), "data.parquet missing"
    
    df = pd.read_parquet("brick/data.parquet")
    print(f"Data shape: {df.shape}")
    assert len(df) > 0, "Data is empty"
    
    # Check columns
    required_cols = ["smiles", "target_slug", "activity_standard", "value_type"]
    for col in required_cols:
        assert col in df.columns, f"Column {col} missing"
        
    print("Test passed!")

if __name__ == "__main__":
    test_brick()
