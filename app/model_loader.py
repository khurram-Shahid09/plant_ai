import torch
from transformers import AutoModelForImageClassification

class ModelLoader:
    _instance = None
    _model = None
    _id2label = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelLoader, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance

    def _load_model(self):
        print("Initializing model (this happens only once)...")
        model_id = "linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification"
        self._model = AutoModelForImageClassification.from_pretrained(model_id)
        self._model.eval()
        self._id2label = self._model.config.id2label

    def get_model(self):
        return self._model
        
    def get_labels(self):
        return self._id2label
