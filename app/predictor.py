import torch
from torchvision import transforms
from PIL import Image
from app.model_loader import ModelLoader

class Predictor:
    def __init__(self):
        loader = ModelLoader()
        self.model = loader.get_model()
        self.id2label = loader.get_labels()
        
        self.transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])

    def predict(self, image: Image.Image):
        image = image.convert("RGB")
        inputs = self.transform(image).unsqueeze(0)
        
        with torch.no_grad():
            outputs = self.model(inputs)
            
        logits = outputs.logits
        probs = torch.nn.functional.softmax(logits, dim=-1)[0]
        
        top3_prob, top3_indices = torch.topk(probs, 3)
        
        top_predictions = []
        for i in range(3):
            idx = top3_indices[i].item()
            prob = top3_prob[i].item() * 100
            label = self.id2label[idx]
            top_predictions.append({"label": label, "confidence": round(prob, 2)})
            
        best_pred = top_predictions[0]
        return best_pred, top_predictions
