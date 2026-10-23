"""
FastAPI Main Application for Crop Disease Detection & Advisory System
"""

import os
from fastapi import FastAPI, File, UploadFile, Form, Header, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.model_runner import classifier_instance
from app.advisory_database import get_advisory_data, DISEASE_ADVISORY
from app.auth import register_user, authenticate_user, verify_token, save_scan_history, get_scan_history
from app.tts_service import generate_speech_audio

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = FastAPI(
    title="Crop Disease Detection & Advisory System",
    description="AI-powered plant leaf disease classification & treatment advisory system.",
    version="2.0.0"
)

static_path = os.path.join(BASE_DIR, "static")
templates_path = os.path.join(BASE_DIR, "templates")

os.makedirs(static_path, exist_ok=True)
os.makedirs(templates_path, exist_ok=True)

app.mount("/static", StaticFiles(directory=static_path), name="static")
templates = Jinja2Templates(directory=templates_path)

@app.get("/", response_class=HTMLResponse)
async def home_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "diseases": DISEASE_ADVISORY})

@app.get("/crops", response_class=HTMLResponse)
async def crops_page(request: Request):
    return templates.TemplateResponse("crops.html", {"request": request, "diseases": DISEASE_ADVISORY})

@app.get("/calculator", response_class=HTMLResponse)
async def calculator_page(request: Request):
    return templates.TemplateResponse("calculator.html", {"request": request})

@app.post("/api/auth/register")
async def api_register(payload: dict):
    full_name = payload.get("full_name", "")
    email = payload.get("email", "")
    password = payload.get("password", "")
    res = register_user(full_name, email, password)
    if not res["success"]:
        raise HTTPException(status_code=400, detail=res["message"])
    return res

@app.post("/api/auth/login")
async def api_login(payload: dict):
    email = payload.get("email", "")
    password = payload.get("password", "")
    remember_me = payload.get("remember_me", False)
    res = authenticate_user(email, password, remember_me)
    if not res["success"]:
        raise HTTPException(status_code=401, detail=res["message"])
    return res

@app.get("/api/auth/me")
async def api_me(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        return {"valid": False}
    token = authorization.split("Bearer ")[1]
    return verify_token(token)

@app.post("/api/predict")
async def api_predict(
    file: UploadFile = File(...),
    lang: str = Form("en"),
    authorization: str = Header(None)
):
    if file.content_type and not (file.content_type.startswith("image/") or file.content_type == "application/octet-stream"):
        raise HTTPException(status_code=400, detail="Uploaded file is not a valid image format.")

    image_bytes = await file.read()
    
    try:
        prediction = classifier_instance.predict_image(image_bytes)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

    predicted_class = prediction["predicted_class"]
    confidence = prediction["confidence"]
    
    advisory = get_advisory_data(predicted_class, lang=lang)
    
    tts_text = f"Diagnosis: {advisory.get('disease_name')}. Symptoms: {advisory.get('symptoms')}. Organic Treatment: {advisory.get('organic_treatment')}"
    audio_url = generate_speech_audio(tts_text, lang=lang)

    if authorization and authorization.startswith("Bearer "):
        token = authorization.split("Bearer ")[1]
        user_info = verify_token(token)
        if user_info.get("valid"):
            save_scan_history(
                email=user_info["email"],
                crop_name=advisory.get("crop", "Crop"),
                disease_name=advisory.get("disease_name", predicted_class),
                confidence=confidence,
                advisory_summary=advisory.get("organic_treatment", "")
            )

    return {
        "success": True,
        "prediction": prediction,
        "advisory": advisory,
        "audio_url": audio_url,
        "speech_text": tts_text
    }

@app.post("/api/tts")
async def api_tts(payload: dict):
    text = payload.get("text", "")
    lang = payload.get("lang", "en")
    audio_url = generate_speech_audio(text, lang=lang)
    return {"audio_url": audio_url}

@app.get("/api/history")
async def api_history(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")
    token = authorization.split("Bearer ")[1]
    user_info = verify_token(token)
    if not user_info.get("valid"):
        raise HTTPException(status_code=401, detail="Invalid token")
    
    history = get_scan_history(user_info["email"])
    return {"history": history}

@app.get("/api/advisory/{disease_key}")
async def api_get_advisory(disease_key: str, lang: str = "en"):
    return get_advisory_data(disease_key, lang=lang)
