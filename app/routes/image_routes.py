from fastapi import APIRouter, UploadFile, File
from PIL import Image
import io

from app.services.model_service import predict
from app.services.postprocess import format_output

router = APIRouter()

@router.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")

    label, confidence = predict(image)

    result = format_output(label, confidence)

    return result