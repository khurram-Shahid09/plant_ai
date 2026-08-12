import torch
from transformers import AutoModelForImageClassification
from torchvision import transforms
from PIL import Image
import urllib.request

def test_model():
    model_id = "linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification"
    
    print(f"Loading model from {model_id}...")
    try:
        model = AutoModelForImageClassification.from_pretrained(model_id)
        print("Model loaded successfully.")
    except Exception as e:
        print("Error loading model:", e)
        return

    # Print classes
    classes = list(model.config.id2label.values())
    print(f"Number of classes: {len(classes)}")
    print("Sample classes:", classes[:5])

    # Create a random test image for verification
    print("Generating random test image...")
    image = Image.new('RGB', (256, 256), color = (73, 109, 137))
    
    # Process
    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    
    inputs = transform(image).unsqueeze(0)
    
    with torch.no_grad():
        outputs = model(inputs)
    
    logits = outputs.logits
    predicted_class_idx = logits.argmax(-1).item()
    
    print("Predicted class:", model.config.id2label[predicted_class_idx])

if __name__ == "__main__":
    test_model()
