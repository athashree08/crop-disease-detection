from app.model.labels import LABEL_MAP

CONF_THRESHOLD = 0.2  # Lowered to 0.2 for better sensitivity with new fine-tuned model


def format_output(label, confidence):

    if confidence < CONF_THRESHOLD:
        return {
            "disease": "Uncertain",
            "confidence": round(confidence, 2),
            "message": "Try a clearer or more close-up picture of the leaf."
        }

    # Robust matching: lowercase and underscore-based
    norm_label = label.lower().replace(" with ", "_").replace(" ", "_")
    
    # Check for direct mapping or normalized mapping
    mapped = LABEL_MAP.get(norm_label) or LABEL_MAP.get(label.lower())

    if mapped:
        return {
            "disease": mapped["name"],
            "confidence": round(confidence, 2),
            "cause": mapped.get("cause"),
            "action": mapped.get("action")
        }

    # If the model detects something outside our localized crop set
    return {
        "disease": "Non-supported Crop",
        "confidence": round(confidence, 2),
        "message": f"Khet AI is optimized for Tomato, Potato, Chilli, Maize, and Tulsi. Detection: {label}"
    }