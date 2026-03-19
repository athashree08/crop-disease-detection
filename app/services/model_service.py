from transformers import AutoImageProcessor, AutoModelForImageClassification
import torch

model_name = "linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification"

processor = AutoImageProcessor.from_pretrained(model_name)
model = AutoModelForImageClassification.from_pretrained(model_name)

model.eval()

# 🔥 ADD THIS
id2label = model.config.id2label


def predict(image):
    inputs = processor(images=image, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)

        confidence, predicted = torch.max(probs, 1)

    label = id2label[predicted.item()]

    return label, confidence.item()