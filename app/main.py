from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from PIL import Image
import io
import uvicorn

from app.predictor import Predictor
from app.recommendation_service import RecommendationService
from app.config import CONFIDENCE_THRESHOLD

app = FastAPI(title="Plant AI Analyzer")

predictor = Predictor()
recommendation_service = RecommendationService()

@app.post("/api/v1/plant/analyze")
async def analyze_plant(image: UploadFile = File(...)):
    if not image.filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        raise HTTPException(status_code=400, detail="Invalid file type. Only JPG, JPEG, and PNG are supported.")
        
    try:
        content = await image.read()
        pil_image = Image.open(io.BytesIO(content))
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid or corrupt image file.")
        
    try:
        best_pred, top_preds = predictor.predict(pil_image)
        
        confidence = best_pred["confidence"]
        raw_label = best_pred["label"]
        
        info = recommendation_service.get_info(raw_label)
        
        if confidence < CONFIDENCE_THRESHOLD:
            return JSONResponse(content={
                "success": False,
                "status": "uncertain",
                "message": "The model is not confident enough to provide a reliable diagnosis.",
                "top_predictions": top_preds,
                "recommendations": {
                    "treatment": [],
                    "fertilizer": [],
                    "prevention": []
                }
            })
            
        response_data = {
            "success": True,
            "prediction": {
                "plant_name": info["parsed"]["plant_name"],
                "urdu_plant_name": info["urdu_plant_name"],
                "plant_type": info["plant_type"],
                "health_status": info["parsed"]["health_status"],
                "disease": info["parsed"]["disease"],
                "urdu_disease_name": info["recommendations"].get("urdu_disease_name", ""),
                "confidence": confidence
            },
            "top_predictions": top_preds,
            "recommendations": info["recommendations"]
        }
        return JSONResponse(content=response_data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
