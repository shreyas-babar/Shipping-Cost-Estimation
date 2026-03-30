#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import pandas as pd
import numpy as np
import joblib
from PIL import Image

# ===========================
# 1️⃣ Page Configuration
# ===========================
st.set_page_config(
    page_title="Shipping Cost Estimator 🚢",
    page_icon="🚢",
    layout="centered"
)

# ===========================
# 2️⃣ Custom Styling
# ===========================
page_bg = """
<style>
/* Background (image or video frame) */
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1543269865-cbf427effbad");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Sidebar background (optional) */
[data-testid="stSidebar"] {
    background-color: rgba(0, 0, 0, 0.4);
}

/* Title styling */
h1 {
    text-align: center;
    color: #ffffff;
    font-family: 'Poppins', sans-serif;
    font-size: 2.5em;
    text-shadow: 2px 2px 5px rgba(0,0,0,0.6);
}

/* Labels and text */
label, .stSelectbox label, .stNumberInput label {
    color: #ffffff !important;
    font-weight: 600;
    font-family: 'Poppins', sans-serif;
}

/* Button styling */
div.stButton > button:first-child {
    background-color: #0078ff;
    color: white;
    border-radius: 12px;
    border: none;
    font-size: 18px;
    font-weight: 600;
    padding: 10px 30px;
    transition: 0.3s;
}
div.stButton > button:first-child:hover {
    background-color: #00b4d8;
    transform: scale(1.05);
}

/* Success message box */
.stSuccess {
    background-color: rgba(255,255,255,0.2);
    color: #ffffff;
    border-radius: 10px;
    font-size: 20px;
    text-align: center;
    padding: 10px;
}

/* Input boxes */
.css-1n543e5, .stNumberInput input, .stSelectbox div {
    border-radius: 10px !important;
    background-color: rgba(255,255,255,0.8) !important;
    color: #000000 !important;
}

/* Centering main container */
.block-container {
    backdrop-filter: blur(10px);
    background-color: rgba(0,0,0,0.35);
    border-radius: 20px;
    padding: 40px;
    margin-top: 50px;
}
</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

# ===========================
# 3️⃣ Load Model & Data
# ===========================
model = joblib.load("shipping_model.pkl")
encoder = joblib.load("shipping_encoder.pkl")
df = pd.read_csv("Port_shipment.csv")

cat_cols = ['Origin_Port', 'Destination_Port', 'Container_Size', 'Cargo_Category']
num_cols = ['Weight_tons']

# ===========================
# 4️⃣ UI Components
# ===========================
st.markdown("<h1>🚢 Shipping Cost Estimator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:white;'>Estimate your shipping cost between ports instantly 🌍</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    origin = st.selectbox("Select Origin Port", sorted(df['Origin_Port'].unique()))
    container_size = st.selectbox("Select Container Size", sorted(df['Container_Size'].unique()))
with col2:
    destination = st.selectbox("Select Destination Port", sorted(df['Destination_Port'].unique()))
    cargo_category = st.selectbox("Select Cargo Category", sorted(df['Cargo_Category'].unique()))

weight = st.number_input("Enter Weight (in tons)", min_value=0.1, max_value=1000.0, value=1.0, step=0.1)

# ===========================
# 5️⃣ Prediction
# ===========================
if st.button("💰 Estimate Shipping Cost"):
    input_df = pd.DataFrame({
        'Origin_Port': [origin],
        'Destination_Port': [destination],
        'Container_Size': [container_size],
        'Cargo_Category': [cargo_category],
        'Weight_tons': [weight]
    })

    # Encode & predict
    input_cat = encoder.transform(input_df[cat_cols])
    input_final = np.concatenate([input_cat.toarray(), input_df[num_cols].values], axis=1)
    estimated_cost = model.predict(input_final)[0]

    st.success(f"💸 Estimated Shipping Cost: **${estimated_cost:,.2f}**")

# ===========================
# 6️⃣ Optional Logo/Footer
# ===========================
st.markdown("""
<hr>
<p style='text-align:center; color:white; font-size:14px;'>
Developed with ❤️ by <b>AI&DS DEPARTMENT</b> | Powered by <b>Streamlit</b>
</p>
""", unsafe_allow_html=True)


# In[3]:


#get_ipython().system('jupyter nbconvert --to script CargoX.ipynb')


# In[ ]:




