import re

def parse_label(raw_label: str):
    """
    Parses PlantVillage or formatted labels.
    """
    raw = raw_label.replace("_", " ")
    
    if "healthy" in raw.lower():
        health_status = "Healthy"
        disease = None
        plant_name = raw.lower().replace("healthy", "").strip().title()
        if "___" in raw_label:
            plant_name = raw_label.split("___")[0].replace("_", " ").strip().title()
        plant_name = plant_name.replace("Plant", "").strip()
        return {"plant_name": plant_name, "disease": disease, "health_status": health_status}
    
    health_status = "Diseased"
    
    if "___" in raw_label:
        parts = raw_label.split("___")
        plant_name = parts[0].replace("_", " ").strip().title()
        disease = parts[1].replace("_", " ").strip().title() if len(parts) > 1 else "Unknown"
    elif " with " in raw_label.lower():
        parts = re.split(r'\swith\s', raw_label, flags=re.IGNORECASE)
        plant_name = parts[0].strip().title()
        disease = parts[1].strip().title() if len(parts) > 1 else "Unknown"
    else:
        words = raw_label.split(" ")
        plant_name = words[0].title()
        disease = " ".join(words[1:]).title() if len(words) > 1 else "Unknown"

    plant_name = plant_name.replace("Plant", "").strip()
    return {"plant_name": plant_name, "disease": disease, "health_status": health_status}
