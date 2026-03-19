CLASS_NAMES = [
    "Tomato_Healthy", "Tomato_Early_Blight", "Tomato_Late_Blight", "Tomato_Leaf_Spot",
    "Potato_Healthy", "Potato_Early_Blight", "Potato_Late_Blight",
    "Chilli_Healthy", "Chilli_Leaf_Curl",
    "Maize_Healthy", "Maize_Rust",
    "Tulsi_Healthy", "Tulsi_Fungal"
]

LABEL_MAP = {
    # Tomato
    "tomato_blight": {
        "name": "Tomato Blight",
        "cause": "Fungal infection (Late/Early Blight).",
        "action": "Remove infected leaves and apply fungicide."
    },
    "tomato_leaf_spot": {
        "name": "Tomato Leaf Spot",
        "cause": "Septoria or Bacterial spot.",
        "action": "Avoid overhead watering; use copper spray."
    },
    "tomato_healthy": {
        "name": "Healthy Tomato",
        "cause": "No disease detected.",
        "action": "Maintain monitoring."
    },
    
    # Potato
    "potato_blight": {
        "name": "Potato Blight",
        "cause": "Phytophthora or Alternaria infection.",
        "action": "Immediate fungicide application required."
    },
    "potato_healthy": {
        "name": "Healthy Potato",
        "cause": "No disease detected.",
        "action": "No action needed."
    },
    
    # Chilli
    "chilli_leaf_curl": {
        "name": "Chilli Leaf Curl Virus",
        "cause": "Virus transmitted by whiteflies.",
        "action": "Control whiteflies with sticky traps."
    },
    "chilli_healthy": {
        "name": "Healthy Chilli",
        "cause": "Proper growth.",
        "action": "No action needed."
    },

    # Maize
    "maize_rust": {
        "name": "Maize Rust",
        "cause": "Puccinia sorghi fungi.",
        "action": "Use rust-resistant varieties."
    },
    "maize_healthy": {
        "name": "Healthy Maize",
        "cause": "Good soil health.",
        "action": "Monitor regularly."
    },

    # Tulsi
    "tulsi_fungal": {
        "name": "Tulsi Fungal Infection",
        "cause": "Airborne fungal pathogens.",
        "action": "Spray neem oil; avoid excessive humidity."
    },
    "tulsi_healthy": {
        "name": "Healthy Tulsi",
        "cause": "Healthy sacred growth.",
        "action": "Provide sunlight and fresh air."
    }
}