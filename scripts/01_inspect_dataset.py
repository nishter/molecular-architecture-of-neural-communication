from pathlib import Path
import scanpy as sc
import pandas as pd

DATA_DIR = Path("data/raw")

files = list(DATA_DIR.glob("*.h5ad"))

if not files:
    print("\nNo .h5ad dataset found.")
    print("Place your downloaded dataset inside data/raw/")
    print("Then run this script again.")
    raise SystemExit(0)

dataset_path = files[0]

print("\nNEURAL CODES | DATASET INSPECTION")
print("=" * 55)
print(f"Dataset: {dataset_path.name}")

adata = sc.read_h5ad(dataset_path)

print("\nDATA DIMENSIONS")
print(f"Cells/observations: {adata.n_obs:,}")
print(f"Genes/variables:    {adata.n_vars:,}")

print("\nOBSERVATION METADATA")
print(adata.obs.columns.tolist())

print("\nVARIABLE METADATA")
print(adata.var.columns.tolist())

print("\nPOSSIBLE BIOLOGICAL METADATA FIELDS")

keywords = [
    "cell", "type", "class", "subclass",
    "disease", "diagnosis", "condition",
    "donor", "patient", "sample",
    "region", "sex", "age"
]

for column in adata.obs.columns:
    if any(word in column.lower() for word in keywords):
        print(f"\n{column}")
        print(adata.obs[column].value_counts(dropna=False).head(15))

print("\nMISSING VALUES IN OBSERVATION METADATA")
missing = adata.obs.isna().sum()
print(missing[missing > 0].sort_values(ascending=False).head(20))

print("\nDATASET INSPECTION COMPLETE")
