import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
from fpdf import FPDF


# Page Config

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="🫀",
    layout="wide"
)


# Load Model

model = joblib.load("models/heart_model.pkl")
model_columns = joblib.load("models/model_columns.pkl")


# Header

st.markdown("""
<div style='background:linear-gradient(90deg,#2f5bd3,#4f8df7);
padding:25px;border-radius:10px;color:white'>
<h2>🫀 Heart Disease Prediction App</h2>
<p>Developed by Daksh Vasani | Machine Learning Project</p>
<p>This application predicts the risk of heart disease using a trained machine learning model.</p>
</div>
""", unsafe_allow_html=True)

st.write("")


# Gauge Meter

def risk_meter(prob):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prob*100,
        title={'text': "Heart Disease Risk"},
        gauge={
            'axis': {'range': [0,100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0,40], 'color': "green"},
                {'range': [40,70], 'color': "yellow"},
                {'range': [70,100], 'color': "red"}
            ]
        }
    ))

    fig.update_layout(height=300)

    return fig



# PDF Generator

def create_pdf(age, sex, chest_pain, resting_bp, cholesterol, max_hr, oldpeak, result, probability):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial","B",16)
    pdf.cell(0,10,"Heart Disease Prediction Report",ln=True)

    pdf.ln(10)

    pdf.set_font("Arial","",12)

    pdf.cell(0,10,f"Age: {age}",ln=True)
    pdf.cell(0,10,f"Sex: {sex}",ln=True)
    pdf.cell(0,10,f"Chest Pain Type: {chest_pain}",ln=True)
    pdf.cell(0,10,f"Resting Blood Pressure: {resting_bp}",ln=True)
    pdf.cell(0,10,f"Cholesterol: {cholesterol}",ln=True)
    pdf.cell(0,10,f"Maximum Heart Rate: {max_hr}",ln=True)
    pdf.cell(0,10,f"Oldpeak: {oldpeak}",ln=True)

    pdf.ln(10)

    pdf.set_font("Arial","B",14)
    pdf.cell(0,10,f"Prediction Result: {result}",ln=True)

    pdf.cell(0,10,f"Risk Probability: {probability:.2f}",ln=True)

    pdf.ln(10)

    pdf.set_font("Arial","I",10)
    pdf.cell(0,10,"Developed by Daksh Vasani",ln=True)

    return pdf.output(dest="S").encode("latin-1")


# Layout

col1, col2, col3 = st.columns([1.2,1.5,1])


# Patient Input

with col1:

    st.subheader("Patient Medical Information")

    age = st.slider("Age",20,100,50)

    sex = st.selectbox("Sex",["Male","Female"])

    chest_pain = st.selectbox(
        "Chest Pain Type",
        ["ATA","NAP","ASY","TA"]
    )

    resting_bp = st.number_input(
        "Resting Blood Pressure",
        80,200,120
    )

    cholesterol = st.number_input(
        "Cholesterol",
        100,600,200
    )

    max_hr = st.number_input(
        "Maximum Heart Rate",
        60,220,150
    )

    oldpeak = st.number_input(
        "Oldpeak",
        0.0,10.0,1.0
    )

    predict = st.button("Predict Heart Disease Risk")


# Prediction Result

with col2:

    st.subheader("Prediction Result")

    if predict:

        input_dict = {
            "Age": age,
            "RestingBP": resting_bp,
            "Cholesterol": cholesterol,
            "MaxHR": max_hr,
            "Oldpeak": oldpeak,

            "Sex_M": 1 if sex=="Male" else 0,

            "ChestPainType_ATA":1 if chest_pain=="ATA" else 0,
            "ChestPainType_NAP":1 if chest_pain=="NAP" else 0,
            "ChestPainType_TA":1 if chest_pain=="TA" else 0
        }

        input_df = pd.DataFrame([input_dict])
        input_df = input_df.reindex(columns=model_columns, fill_value=0)

        prediction = model.predict(input_df)
        prob = model.predict_proba(input_df)[0][1]

        # Risk Meter
        st.plotly_chart(risk_meter(prob), use_container_width=True)

        if prediction[0] == 1:
            result = "High Risk of Heart Disease"
            st.error("🚨 High Risk of Heart Disease")
        else:
            result = "Low Risk of Heart Disease"
            st.success("💯 Low Risk of Heart Disease")

        st.metric("Prediction Probability",f"{prob:.2f}")

        # PDF Download
        pdf = create_pdf(age,sex,chest_pain,resting_bp,cholesterol,max_hr,oldpeak,result,prob)

        st.download_button(
            label="Download Report (PDF)",
            data=pdf,
            file_name="heart_disease_report.pdf",
            mime="application/pdf"
        )

    else:
        st.info("Enter patient data and click predict.")


# Project Info

with col3:

    st.subheader("🫀 Project Information")

    st.write("**Application:** Heart Disease Prediction System")
    st.write("**Model Used:** Logistic Regression")
    st.write("**Developer:** Daksh Vasani")

    st.write("""
This project demonstrates how Machine Learning can assist
in predicting heart disease risk using clinical features.
""")

    st.write("Built with **Python, Pandas, Scikit-learn, Streamlit**")

    st.markdown("[GitHub](https://github.com/vasani007) | [instagram](https://www.instagram.com/the_daksh.vasani_/)")
