CLASS_NAMES = [
    "Apple Scab", "Apple Black Rot", "Apple Cedar Rust", "Apple Healthy",
    "Blueberry Healthy",
    "Cherry Powdery Mildew", "Cherry Healthy",
    "Corn Cercospora Leaf Spot", "Corn Common Rust", "Corn Northern Leaf Blight", "Corn Healthy",
    "Grape Black Rot", "Grape Esca", "Grape Leaf Blight", "Grape Healthy",
    "Orange Haunglongbing",
    "Peach Bacterial Spot", "Peach Healthy",
    "Pepper Bell Bacterial Spot", "Pepper Bell Healthy",
    "Potato Early Blight", "Potato Late Blight", "Potato Healthy",
    "Raspberry Healthy",
    "Soybean Healthy",
    "Squash Powdery Mildew",
    "Strawberry Leaf Scorch", "Strawberry Healthy",
    "Tomato Bacterial Spot", "Tomato Early Blight", "Tomato Late Blight",
    "Tomato Leaf Mold", "Tomato Septoria Leaf Spot",
    "Tomato Spider Mites", "Tomato Target Spot",
    "Tomato Mosaic Virus", "Tomato Yellow Leaf Curl Virus", "Tomato Healthy"
]

LABEL_MAP = {
    "Tomato Early Blight": {
        "name": "Tomato fungal infection",
        "cause": "Fungal disease due to moisture",
        "action": "Spray fungicide and remove affected leaves"
    },
    "Tomato Late Blight": {
        "name": "Severe tomato leaf disease",
        "cause": "Water mold infection (spreads in humidity)",
        "action": "Apply fungicide immediately and improve drainage"
    },
    "Tomato Leaf Mold": {
        "name": "Leaf mold disease",
        "cause": "High humidity fungal growth",
        "action": "Improve ventilation and apply fungicide"
    },
    "Tomato Septoria Leaf Spot": {
        "name": "Leaf spot disease",
        "cause": "Fungal infection due to wet conditions",
        "action": "Remove infected leaves and spray fungicide"
    },
    "Tomato Spider Mites": {
        "name": "Pest attack (mites)",
        "cause": "Insect infestation in dry conditions",
        "action": "Use insecticide or neem oil spray"
    },
    "Tomato Mosaic Virus": {
        "name": "Viral disease",
        "cause": "Virus spread through tools or insects",
        "action": "Remove infected plants and disinfect tools"
    },
    "Tomato Yellow Leaf Curl Virus": {
        "name": "Leaf curl virus",
        "cause": "Whitefly-transmitted virus",
        "action": "Control insects and remove infected plants"
    },
    "Tomato Healthy": {
        "name": "Healthy plant",
        "cause": "No disease detected",
        "action": "No action needed"
    },

    "Potato Early Blight": {
        "name": "Potato fungal infection",
        "cause": "Fungal disease",
        "action": "Apply fungicide and rotate crops"
    },
    "Potato Late Blight": {
        "name": "Severe potato disease",
        "cause": "Water mold infection",
        "action": "Immediate fungicide spray required"
    },
    "Potato Healthy": {
        "name": "Healthy plant",
        "cause": "No disease detected",
        "action": "No action needed"
    },

    "Corn Common Rust": {
        "name": "Rust disease",
        "cause": "Fungal infection",
        "action": "Use resistant seeds or fungicide"
    },
    "Corn Northern Leaf Blight": {
        "name": "Leaf blight disease",
        "cause": "Fungal infection",
        "action": "Apply fungicide and monitor spread"
    },
    "Corn Healthy": {
        "name": "Healthy plant",
        "cause": "No disease detected",
        "action": "No action needed"
    },

    "Pepper Bell Bacterial Spot": {
        "name": "Bacterial leaf disease",
        "cause": "Bacterial infection",
        "action": "Use copper-based spray"
    },
    "Pepper Bell Healthy": {
        "name": "Healthy plant",
        "cause": "No disease detected",
        "action": "No action needed"
    }
}