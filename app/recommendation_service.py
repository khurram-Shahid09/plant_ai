import json
import os
from app.label_parser import parse_label

class RecommendationService:
    def __init__(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        meta_path = os.path.join(base_dir, "data", "plant_metadata.json")
        rec_path = os.path.join(base_dir, "data", "recommendations.json")
        
        with open(meta_path, "r") as f:
            self.metadata = json.load(f)
            
        with open(rec_path, "r") as f:
            self.recommendations = json.load(f)
            
    def get_info(self, raw_label: str):
        parsed = parse_label(raw_label)
        plant_name = parsed["plant_name"]
        disease = parsed["disease"]
        
        plant_type = "Unknown Crop Type"
        urdu_plant_name = plant_name # Fallback
        for key, val in self.metadata.items():
            if key.lower() == plant_name.lower():
                plant_type = val.get("type", "Unknown Crop Type")
                urdu_plant_name = val.get("urdu_name", plant_name)
                break
                
        rec = self.recommendations.get("default")
        if disease:
            for key, val in self.recommendations.items():
                if key.lower() in disease.lower():
                    rec = val
                    break
                
        if parsed["health_status"] == "Healthy":
            rec = {
                "urdu_disease_name": "کوئی بیماری نہیں",
                "treatment": ["No treatment needed for healthy plants."],
                "urdu_treatment": ["صحت مند پودوں کے لیے کسی علاج کی ضرورت نہیں ہے۔"],
                "fertilizer": ["Maintain standard balanced nutrition."],
                "urdu_fertilizer": ["معیاری متوازن غذائیت برقرار رکھیں۔"],
                "prevention": ["Continue current care routine."],
                "urdu_prevention": ["موجودہ دیکھ بھال جاری رکھیں۔"]
            }
                
        return {
            "parsed": parsed,
            "plant_type": plant_type,
            "urdu_plant_name": urdu_plant_name,
            "recommendations": rec
        }
