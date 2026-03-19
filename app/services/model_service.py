from transformers import AutoImageProcessor, AutoModelForImageClassification
import torch
import cv2
import numpy as np
from PIL import Image

import os
import json

model_name = "linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification"
local_model_path = os.path.join(os.path.dirname(__file__), "..", "model", "plant_model.pth")
local_config_path = os.path.join(os.path.dirname(__file__), "..", "model", "model_config.json")

processor = AutoImageProcessor.from_pretrained(model_name)

# 1. Try Loading Local Trained Model (Targeted for 5 Local Crops)
if os.path.exists(local_model_path) and os.path.exists(local_config_path):
    print("🤖 Loading Custom Khet AI Model (Tulsi-optimized EfficientNet)...")
    from torchvision import models
    import torch.nn as nn
    
    with open(local_config_path, 'r') as f:
        config_data = json.load(f)
    
    id2label = {int(k): v for k, v in config_data["id2label"].items()}
    num_classes = len(id2label)
    
    # Matching architecture: EfficientNet_B0
    model = models.efficientnet_b0()
    num_ftrs = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(num_ftrs, num_classes)
    model.load_state_dict(torch.load(local_model_path, map_location='cpu'))
    is_hf_model = False
else:
    # 2. Fallback to Pre-trained generic model
    print("🌍 Loading Pre-trained Generic Model...")
    model = AutoModelForImageClassification.from_pretrained(model_name)
    id2label = model.config.id2label
    is_hf_model = True

model.eval()

def enhance_image(image: Image.Image) -> Image.Image:
    # ... (rest of the enhancement code remains the same)
    # Convert PIL Image to OpenCV BGR format
    img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    denoised = cv2.fastNlMeansDenoisingColored(img_cv, None, 10, 10, 7, 21)
    lab = cv2.cvtColor(denoised, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    cl = clahe.apply(l)
    limg = cv2.merge((cl, a, b))
    enhanced_contrast = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
    kernel = np.array([[-1, -1, -1], [-1, 9, -1], [-1, -1, -1]])
    sharper = cv2.filter2D(enhanced_contrast, -1, kernel)
    final_pil = Image.fromarray(cv2.cvtColor(sharper, cv2.COLOR_BGR2RGB))
    return final_pil.resize((224, 224), Image.Resampling.LANCZOS)

def predict(image):
    enhanced_img = enhance_image(image)
    inputs = processor(images=enhanced_img, return_tensors="pt")

    with torch.no_grad():
        if is_hf_model:
            outputs = model(**inputs)
            logits = outputs.logits
        else:
            # Torchvision model takes pixel_values directly
            logits = model(inputs['pixel_values'])
            
        probs = torch.softmax(logits, dim=1)
        confidence, predicted = torch.max(probs, 1)

    label = id2label[int(predicted.item())]
    return label, confidence.item()