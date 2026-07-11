from fastapi import FastAPI, UploadFile, File
from app.validator import validate_yaml

app = FastAPI()

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()
    result = validate_yaml(content)
    return result