import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader, ConcatDataset
import os

class CropDiseaseDataset(torch.utils.data.Dataset):
    """
    A custom wrapper to load the nested crop/disease structure.
    Merges 'crop' and 'disease' into a single label: 'crop_disease'.
    """
    def __init__(self, root_dir, transform=None):
        self.root_dir = root_dir
        self.transform = transform
        self.samples = []
        self.class_to_idx = {}
        
        # Build samples from nested structure: dataset/crop/disease/image.jpg
        all_classes = []
        for crop in sorted(os.listdir(root_dir)):
            crop_path = os.path.join(root_dir, crop)
            if not os.path.isdir(crop_path): continue
            
            for disease in sorted(os.listdir(crop_path)):
                disease_path = os.path.join(crop_path, disease)
                if not os.path.isdir(disease_path): continue
                
                class_name = f"{crop}_{disease}"
                if class_name not in self.class_to_idx:
                    self.class_to_idx[class_name] = len(self.class_to_idx)
                
                class_idx = self.class_to_idx[class_name]
                for img_name in os.listdir(disease_path):
                    if img_name.lower().endswith(('.png', '.jpg', '.jpeg')):
                        self.samples.append((os.path.join(disease_path, img_name), class_idx))

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        path, label = self.samples[idx]
        from PIL import Image
        img = Image.open(path).convert('RGB')
        if self.transform:
            img = self.transform(img)
        return img, label

def get_data_loader(dataset_path='dataset', batch_size=32, shuffle=True):
    """Default loader with enhanced crop-disease transforms."""
    train_transforms = transforms.Compose([
        transforms.RandomResizedCrop(224, scale=(0.8, 1.0)), # Handles different zoom levels
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(), # Leaf can be any orientation
        transforms.RandomRotation(30), # Increase rotation range
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    
    dataset = CropDiseaseDataset(dataset_path, transform=train_transforms)
    return DataLoader(dataset, batch_size=batch_size, shuffle=shuffle)

if __name__ == '__main__':
    print("PyTorch Dataset Loader module ready.")
    # Example usage:
    # loader = get_data_loader('dataset')
    # images, labels = next(iter(loader))
    # print(f"Batch shape: {images.shape}")
