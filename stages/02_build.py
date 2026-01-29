import json
import glob
import os
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

def build_brick():
    print("Loading receptor metadata...")
    with open("download/receptor_list.json", "r") as f:
        receptors = json.load(f)
    
    # Create a lookup for receptor metadata
    rec_meta = {}
    for r in receptors:
        rec_meta[r['entry_name']] = {
            'target_accession': r.get('accession'),
            'target_class': r.get('receptor_class'),
            'target_family': r.get('receptor_family'),
            'target_species': r.get('species'),
            'target_subfamily': r.get('subfamily')
        }
    
    print("Processing ligand files...")
    files = glob.glob("download/receptors/*.json")
    
    # We'll process in chunks to avoid memory issues, though 2500 files * ~1000 rows might fit in memory.
    # Total rows could be ~2M. It should fit in memory (pandas).
    
    all_data = []
    
    for i, file_path in enumerate(files):
        entry_name = os.path.basename(file_path).replace(".json", "")
        
        try:
            with open(file_path, "r") as f:
                ligands = json.load(f)
            
            if not ligands:
                continue
                
            # Convert to list of dicts with extra info
            meta = rec_meta.get(entry_name, {})
            
            for lig in ligands:
                # lig is a dict
                # Add metadata
                row = {
                    'target_slug': entry_name,
                    **meta,
                    'ligand_name': lig.get('Ligand name'),
                    'ligand_type': lig.get('Ligand type'),
                    'smiles': lig.get('Smiles'),
                    'activity_p': lig.get('Activity value (P)'),
                    'activity_standard': lig.get('Activity value (Standard)'),
                    'value_type': lig.get('Value type'),
                    'assay_type': lig.get('Assay type'),
                    'assay_description': lig.get('Assay description'),
                    'source': lig.get('Source'),
                    'doi': lig.get('DOI'),
                    # Keep original just in case? No, map cleanly.
                }
                all_data.append(row)
                
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
            
        if i % 100 == 0:
            print(f"Processed {i}/{len(files)} files...")

    print(f"Total records: {len(all_data)}")
    
    if not all_data:
        print("No data found!")
        return

    df = pd.DataFrame(all_data)
    
    # Cleaning
    # Convert numeric columns
    df['activity_standard'] = pd.to_numeric(df['activity_standard'], errors='coerce')
    df['activity_p'] = pd.to_numeric(df['activity_p'], errors='coerce')
    
    # Standardize SMILES column name to 'smiles' (already done)
    
    print("Saving to parquet...")
    os.makedirs("brick", exist_ok=True)
    table = pa.Table.from_pandas(df)
    pq.write_table(table, "brick/data.parquet")
    print("Done.")

if __name__ == "__main__":
    build_brick()
