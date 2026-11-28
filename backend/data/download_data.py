"""
Script to download and organize PlantVillage dataset using Kaggle API.
Prerequisites:
  1. Create a Kaggle account at https://www.kaggle.com
  2. Navigate to 'Account' -> 'Create New Token'. This downloads `kaggle.json`.
  3. Place `kaggle.json` in:
     - Windows: %USERPROFILE%\\.kaggle\\kaggle.json
     - Linux/macOS: ~/.kaggle/kaggle.json
"""
import os
import sys
import zipfile
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PLANTVILLAGE_DIR = DATA_DIR / "plantvillage"

KAGGLE_DATASET = "abdallahalidev/plantvillage-dataset"
# Alternative augmented dataset: "vipoooool/new-plant-diseases-dataset"

def check_kaggle_credentials():
    kaggle_dir = Path.home() / ".kaggle"
    kaggle_json = kaggle_dir / "kaggle.json"
    if not kaggle_json.exists():
        print("=" * 70)
        print("WARNING: Kaggle credentials (kaggle.json) not found!")
        print(f"Expected location: {kaggle_json}")
        print("\nHow to obtain your free Kaggle API key:")
        print("  1. Go to https://www.kaggle.com and sign in.")
        print("  2. Click your profile avatar -> 'Settings' or 'Account'.")
        print("  3. Scroll to the 'API' section and click 'Create New Token'.")
        print(f"  4. Move the downloaded kaggle.json file to {kaggle_json}")
        print("=" * 70)
        return False
    return True

def download_and_extract():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PLANTVILLAGE_DIR.mkdir(parents=True, exist_ok=True)

    if not check_kaggle_credentials():
        print("\nSkipping live download. You can download manually or configure kaggle.json.")
        return False

    try:
        import kaggle
    except ImportError:
        print("Installing kaggle CLI...")
        subprocess.run([sys.executable, "-m", "pip", "install", "kaggle"], check=True)

    zip_path = DATA_DIR / "plantvillage-dataset.zip"
    print(f"Downloading {KAGGLE_DATASET} via Kaggle API...")
    subprocess.run([
        "kaggle", "datasets", "download", "-d", KAGGLE_DATASET, "-p", str(DATA_DIR)
    ], check=True)

    # Find the zip file if name differs
    zips = list(DATA_DIR.glob("*.zip"))
    if zips:
        target_zip = zips[0]
        print(f"Extracting {target_zip} into {PLANTVILLAGE_DIR}...")
        with zipfile.ZipFile(target_zip, 'r') as zip_ref:
            zip_ref.extractall(PLANTVILLAGE_DIR)
        print("Extraction complete!")
        return True
    return False

if __name__ == "__main__":
    download_and_extract()
