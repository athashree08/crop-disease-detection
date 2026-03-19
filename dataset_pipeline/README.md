# Crop Disease Dataset Pipeline

This pipeline provides a complete workflow for building a training-ready dataset for plant disease detection.

## 📁 Structure
```
dataset/
├── tomato/
│   ├── healthy/
│   ├── blight/
│   ├── leaf_spot/
├── potato/
│   ├── healthy/
│   ├── blight/
... and so on
```

## 🚀 Usage

### 1. Install Requirements
```bash
pip install icrawler Pillow ImageHash torch torchvision tqdm numpy
```

### 2. Download Images
Run the downloader (uses Bing to avoid CAPTCHAs):
```bash
python download_images.py
```

### 3. Clean and Deduplicate
Automatic cleaning (removes corrupted, small, and duplicate images):
```bash
python clean_dataset.py
```

### 4. Training
Use the `data_loader.py` to get a PyTorch-compatible batch iterator:
```python
from data_loader import get_data_loader
train_loader = get_data_loader('dataset', batch_size=32)
```

## ✨ Key Features
- **Specific Scraped Queries**: Downloads close-up leaf images.
- **Robust Cleaning**: Converts everything to RGB and removes duplicates via Hashing.
- **PyTorch Ready**: Pre-baked transforms (Resize, Flip, Jitter) and nested directory support.
