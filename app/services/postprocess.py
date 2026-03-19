from app.model.labels import LABEL_MAP

CONF_THRESHOLD = 0.3  # lower slightly


def format_output(label, confidence):

    if confidence < CONF_THRESHOLD:
        return {
            "disease": "Uncertain",
            "confidence": round(confidence, 2),
            "message": "Try clearer leaf image"
        }

    mapped = LABEL_MAP.get(label)

    if mapped:
        return {
            "disease": mapped["name"],
            "confidence": round(confidence, 2),
            "cause": mapped["cause"],
            "action": mapped["action"]
        }

    return {
        "disease": label,
        "confidence": round(confidence, 2)
    }