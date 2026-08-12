import streamlit as st
import requests
from PIL import Image
import io

API_URL = "http://127.0.0.1:8000/api/v1/plant/analyze"

st.set_page_config(page_title="پودوں کی بیماری کا تجزیہ", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;700&display=swap');

html, body, [class*="st-"], .stMarkdown, p, div, h1, h2, h3, span, button {
    font-family: 'Noto Nastaliq Urdu', serif !important;
}

/* Override File Uploader English Text */
div[data-testid="stFileUploader"] section > div > span {
    display: none;
}
div[data-testid="stFileUploader"] section > div::before {
    content: "تصویر ڈریگ کر کے یہاں لائیں";
    font-size: 16px;
    display: block;
    margin-bottom: 5px;
}
div[data-testid="stFileUploader"] section button span {
    display: none;
}
div[data-testid="stFileUploader"] section button::before {
    content: "فائل منتخب کریں";
}
div[data-testid="stFileUploader"] section small {
    display: none;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: right; direction: rtl;'>🌿 پودوں کی بیماری کا تجزیہ</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: right; direction: rtl;'>پودے کی بیماری کی تشخیص اور علاج کی سفارشات حاصل کرنے کے لیے پتے کی تصویر اپلوڈ کریں۔</p>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("پتے کی تصویر اپلوڈ کریں", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="اپلوڈ کی گئی تصویر", use_container_width=True)
    
    if st.button("تجزیہ کریں"):
        with st.spinner("تجزیہ ہو رہا ہے..."):
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format=image.format if image.format else 'JPEG')
            img_byte_arr = img_byte_arr.getvalue()
            
            files = {'image': (uploaded_file.name, img_byte_arr, 'image/jpeg')}
            
            try:
                response = requests.post(API_URL, files=files)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if not data.get("success", False) and data.get("status") == "uncertain":
                        st.warning("ماڈل اس بیماری کی تشخیص کے لیے پراعتماد نہیں ہے۔ براہ کرم واضح تصویر اپلوڈ کریں۔")
                    else:
                        pred = data["prediction"]
                        st.success("تجزیہ مکمل ہو گیا!")
                        
                        st.markdown(f"""
                        <div style='direction: rtl; text-align: right; font-size: 20px; line-height: 1.8; background-color: #f0f2f6; padding: 15px; border-radius: 10px; margin-bottom: 20px; color: black;'>
                            <b>پودا:</b> {pred.get('urdu_plant_name', pred['plant_name'])}<br>
                            <b>صحت:</b> {'صحت مند' if pred['health_status'] == 'Healthy' else 'بیمار'}<br>
                            <b>بیماری:</b> {pred.get('urdu_disease_name', 'کوئی نہیں')}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        recs = data["recommendations"]
                        
                        st.markdown("<h3 style='text-align: right; direction: rtl;'>علاج / ادویات</h3>", unsafe_allow_html=True)
                        for u in recs.get("urdu_treatment", []):
                            st.markdown(f"<div style='text-align: right; direction: rtl; font-size: 18px;'>- {u}</div>", unsafe_allow_html=True)
                            
                        st.markdown("<h3 style='text-align: right; direction: rtl; margin-top: 20px;'>کھاد</h3>", unsafe_allow_html=True)
                        for u in recs.get("urdu_fertilizer", []):
                            st.markdown(f"<div style='text-align: right; direction: rtl; font-size: 18px;'>- {u}</div>", unsafe_allow_html=True)
                            
                        st.markdown("<h3 style='text-align: right; direction: rtl; margin-top: 20px;'>احتیاطی تدابیر</h3>", unsafe_allow_html=True)
                        for u in recs.get("urdu_prevention", []):
                            st.markdown(f"<div style='text-align: right; direction: rtl; font-size: 18px;'>- {u}</div>", unsafe_allow_html=True)
                            
                else:
                    st.error(f"Error analyzing image: {response.status_code}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to the API. Make sure the FastAPI backend is running.")
