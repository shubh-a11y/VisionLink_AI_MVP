import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- CONFIGURATION ---
ENDPOINT = os.getenv("ENDPOINT")
PREDICTION_KEY = os.getenv("PREDICTION_KEY")

st.set_page_config(page_title="VisionLink AI MVP", layout="centered")
st.title("👁️ VisionLink AI")
st.info("Automated Screening for Diabetic Retinopathy & Glaucoma")

uploaded_file = st.file_uploader("Upload a Fundus Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption='Patient Fundus Image', use_container_width=True)
    
    if st.button("Analyze Risk"):
        with st.spinner('Azure AI is analyzing...'):
            try:
                # Setup headers for an octet-stream (image file)
                headers = {
                    'Prediction-Key': PREDICTION_KEY,
                    'Content-Type': 'application/octet-stream'
                }
                
                # Send the uploaded file directly to Azure
                response = requests.post(ENDPOINT, headers=headers, data=uploaded_file.getvalue())
                
                if response.status_code == 200:
                    predictions = response.json()['predictions']
                    # Sort to get the most likely result
                    best_prediction = max(predictions, key=lambda x: x['probability'])
                    tag = best_prediction['tagName']
                    prob = best_prediction['probability'] * 100
                    
                    st.divider()
                    if tag == "Normal":
                        st.success(f"**Result:** {tag} detected with {prob:.2f}% confidence.")
                        with st.expander("Detailed Clinical Insight"):
                            if tag == "Diabetic_Retinopathy":
                                st.write("**Observations:** Microaneurysms and hemorrhages detected in the retinal periphery.")
                                st.write("**Severity:** High. Risk of permanent vision loss if untreated.")
                            elif tag == "Glaucoma":
                                st.write("**Observations:** Abnormal cup-to-disc ratio observed. Potential nerve fiber layer thinning.")
                                st.write("**Severity:** High. Requires intraocular pressure (IOP) measurement.")
                            else:
                                st.write("**Observations:** Retinal structures appear within normal physiological limits.")
        
                        st.write("Recommendation: Routine annual checkup.")
                    else:
                        st.error(f"**High Risk:** {tag} detected with {prob:.2f}% confidence.")
                        with st.expander("Detailed Clinical Insight"):
                            if tag == "Diabetic_Retinopathy":
                                st.write("**Observations:** Microaneurysms and hemorrhages detected in the retinal periphery.")
                                st.write("**Severity:** High. Risk of permanent vision loss if untreated.")
                            elif tag == "Glaucoma":
                                st.write("**Observations:** Abnormal cup-to-disc ratio observed. Potential nerve fiber layer thinning.")
                                st.write("**Severity:** High. Requires intraocular pressure (IOP) measurement.")
                            else:
                                st.write("**Observations:** Retinal structures appear within normal physiological limits.")
                        st.write("Recommendation: **Urgent Referral to Specialist.**")
                else:
                    st.error(f"Azure Error: {response.text}")
                    
            except Exception as e:
                st.error(f"Connection Error: {e}")

