<div align="center">
  <h1>🌿 Plant AI Analyzer (پودوں کی بیماری کا تجزیہ)</h1>
  <p><strong>A Proof-of-Concept Agricultural AI System Localized for Pakistani Farmers</strong></p>
</div>

---

## 📖 Overview

Plant AI is a localized, end-to-end machine learning platform designed to help farmers identify crop diseases and receive actionable, production-ready agricultural recommendations. 

The system leverages a pretrained **MobileNetV2** architecture to classify plant species and diseases from images. To ensure maximum accessibility for local farmers, the frontend interface and all agricultural recommendations (including specific pesticide and fertilizer brand names) have been **fully localized into Urdu**.

## 🏗️ Architecture

The project is structured into three main layers:

1. **AI / Inference Layer (PyTorch):** Uses `AutoModelForImageClassification` from HuggingFace (`linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification`). The model supports 38 different plant/disease classes.
2. **Backend API (FastAPI):** A robust, asynchronous API (`app/main.py`) that handles image parsing, tensor transformations, model inference, and mapping predictions to localized Urdu data structures via the `RecommendationService`.
3. **Frontend Application (Streamlit):** A right-to-left (RTL) formatted, Urdu-first web interface (`streamlit_app.py`) allowing users to easily upload images and view diagnosis reports on any device.

## 🌟 Key Features

* **Localized UI:** Entire frontend is rendered in beautiful `Noto Nastaliq Urdu`.
* **Production-Grade Recommendations:** Recommends actual chemicals and brands available in Pakistan (e.g., *Infinito*, *Score*, *Oberon*, *Copper Oxychloride*) for specific diseases like Late Blight, Spider Mites, and Apple Scab.
* **Resilient Fallbacks:** If the model is uncertain (< 60% confidence) or encounters an unknown disease, it gracefully falls back to advising the user to contact the Punjab Agriculture Helpline.

## 🚀 Quick Start

### 1. Install Dependencies
*(It is recommended to use a virtual environment)*
```bash
# For non-GPU environments, install CPU-only PyTorch first:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# Install project dependencies
pip install -r requirements.txt
```

### 2. Run the FastAPI Backend
Start the backend server on port `8000`. The model will download and cache itself on the first run.
```bash
uvicorn app.main:app --reload
```
*API Docs available at: `http://localhost:8000/docs`*

### 3. Run the Streamlit Frontend
In a separate terminal, launch the user interface on port `8501`.
```bash
streamlit run streamlit_app.py
```

## 🧪 Testing Notes

Currently, the model is trained on the **PlantVillage** dataset, which consists of close-up images of single leaves against solid backgrounds. 
* **Do:** Upload clear, close-up images of individual leaves.
* **Don't:** Upload images of whole fruits or trees with busy, natural backgrounds. (The current model expects leaf topologies and will misclassify whole fruits).

## 🔮 Future Work & Fine-Tuning

To transition this POC into a production-ready field application, the next step is **Transfer Learning**.

```text
training/
├── train.py
├── dataset.py
└── evaluate.py
```

We will freeze the base layers of the MobileNetV2 model and fine-tune the classification head on a custom dataset of **"in-the-wild"** plant images collected from actual farms in Pakistan. This will make the model robust to varying lighting, natural backgrounds, and complex field environments.
