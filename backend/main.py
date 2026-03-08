
from fastapi import FastAPI, UploadFile, File
from ai_modules.image_inspection import inspect_image
from ai_modules.document_analysis import analyze_document
from ai_modules.pattern_detection import detect_patterns

app = FastAPI(title="AI Institution Inspection System")

@app.get("/")
def home():
    return {"message": "AI Inspection System Running"}

@app.post("/inspect/image")
async def facility_inspection(file: UploadFile = File(...)):
    result = inspect_image(await file.read())
    return result

@app.post("/inspect/document")
async def document_inspection(file: UploadFile = File(...)):
    text = (await file.read()).decode("utf-8")
    result = analyze_document(text)
    return result

@app.post("/inspect/pattern")
def pattern_analysis(data: dict):
    result = detect_patterns(data["records"])
    return result
