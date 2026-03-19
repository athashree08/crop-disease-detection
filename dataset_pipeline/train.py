import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import models, transforms
from torch.utils.data import DataLoader
import os
from data_loader import get_data_loader
import json

def train_model(dataset_path='dataset', epochs=5, lr=0.001):
    print("🚀 Starting Fine-tuning process for customized Khet AI model...")
    
    # 1. Load Dataset
    loader = get_data_loader(dataset_path, batch_size=16)
    if not loader:
        print("❌ Dataset not found. Please download images first.")
        return
    
    num_classes = len(loader.dataset.class_to_idx)
    class_names = list(loader.dataset.class_to_idx.keys())
    print(f"📦 Classes Found: {class_names}")

    # 2. Setup Model (Switching to EfficientNet_B0 for superior detail recognition)
    model = models.efficientnet_b0(weights='DEFAULT')
    
    # Unfreeze all layers
    for param in model.parameters():
        param.requires_grad = True
    
    # Target our specific classes
    num_ftrs = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(num_ftrs, num_classes)
    
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = model.to(device)

    # 3. Loss with Class Weights (to fix confusion biases)
    # Calculate simple imbalance weights if some classes have fewer images
    class_counts = {}
    for _, idx in loader.dataset.samples:
        class_counts[idx] = class_counts.get(idx, 0) + 1
    
    weights = [max(class_counts.values()) / class_counts[i] for i in range(num_classes)]
    weights_tensor = torch.tensor(weights).to(device, dtype=torch.float)
    
    criterion = nn.CrossEntropyLoss(weight=weights_tensor)
    optimizer = optim.Adam(model.parameters(), lr=1e-4)

    # 4. Training Loop (20 epochs for deeper learning)
    model.train()
    for epoch in range(20):
        running_loss = 0.0
        for images, labels in loader:
            images, labels = images.to(device), labels.to(device)
            
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item()
        
        print(f"Epoch [{epoch+1}/{epochs}] Loss: {running_loss/len(loader):.4f}")

    # 5. Save Model and Config
    save_path = os.path.join('..', 'app', 'model', 'plant_model.pth')
    config_path = os.path.join('..', 'app', 'model', 'model_config.json')
    
    torch.save(model.state_dict(), save_path)
    
    config = {
        "class_names": class_names,
        "id2label": {i: label for i, label in enumerate(class_names)}
    }
    
    with open(config_path, 'w') as f:
        json.dump(config, f)

    print(f"✅ Success! Trained model saved to '{save_path}'")
    print(f"✅ Config saved to '{config_path}'")

if __name__ == '__main__':
    train_model()
