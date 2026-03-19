import os
import shutil
from PIL import Image
import imagehash
from tqdm import tqdm

def clean_and_deduplicate(base_path):
    """
    1. Remove corrupted/unopenable images
    2. Delete images < 100x100
    3. Convert to RGB
    4. Remove duplicates by hashing
    """
    hashes = {}
    total_removed = 0
    total_cleaned = 0
    
    # Traverse through all subdirectories
    for root, dirs, files in os.walk(base_path):
        if not files: continue
        
        print(f"Cleaning folder: {root}")
        for filename in tqdm(files, desc="Cleaning files"):
            file_path = os.path.join(root, filename)
            
            try:
                # 1. Open and Verify (Check corruption)
                with Image.open(file_path) as img:
                    img.verify()
                
                # Re-open for processing (verify() closes it)
                with Image.open(file_path) as img:
                    # 2. Check dimensions
                    width, height = img.size
                    if width < 100 or height < 100:
                        os.remove(file_path)
                        total_cleaned += 1
                        continue
                    
                    # 3. Handle Duplicates (using Average Hash)
                    # We need a copy to hash properly
                    hash_val = imagehash.average_hash(img)
                    if hash_val in hashes:
                        # Duplicate found
                        os.remove(file_path)
                        total_removed += 1
                        continue
                    else:
                        hashes[hash_val] = file_path
                    
                    # 4. Convert to RGB (to avoid issues with RGBA or palette-based PNGs)
                    rgb_img = img.convert('RGB')
                    # Overwrite with clean RGB version
                    rgb_img.save(file_path, 'JPEG')
                    
            except Exception as e:
                # Corrupted or unopenable
                try:
                    os.remove(file_path)
                    total_cleaned += 1
                except:
                    pass

    print(f"Cleaned (corrupted/small): {total_cleaned}")
    print(f"Removed (duplicates): {total_removed}")
    print("Dataset ready for training!")

if __name__ == '__main__':
    dataset_path = 'dataset'
    if os.path.exists(dataset_path):
        clean_and_deduplicate(dataset_path)
    else:
        print(f"Error: Path '{dataset_path}' does not exist. Run download_images.py first.")
