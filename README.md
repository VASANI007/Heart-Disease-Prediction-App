<!-- 🌌 Header -->
<p align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,100:2c5364&height=220&section=header&text=Heart%20Disease%20Prediction%20App&fontSize=45&fontColor=ffffff&animation=fadeIn"/>
</p>

<!-- ⌨ Typing Animation -->
<p align="center">
<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=24&duration=3000&pause=1000&color=00F7FF&center=true&vCenter=true&width=700&lines=Machine+Learning+Heart+Disease+Prediction;Streamlit+Web+Application;Python+%2B+Scikit-Learn+%2B+Data+Science"/>
</p>

---

# 🏆 Tech Stack

![Python](https://img.shields.io/badge/Python-3670A0?logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)

---

# 📌 Project Overview

This project is a **Heart Disease Prediction Web Application** built using **Machine Learning and Streamlit**.

The system predicts the **risk of heart disease** using clinical features such as age, cholesterol level, chest pain type, blood pressure, and heart rate.

The model analyzes patient data and provides:

- Heart disease risk prediction
- Probability score
- Risk visualization using gauge chart
- Downloadable PDF medical report

The goal of this project is to demonstrate how **Machine Learning can assist in early detection of cardiovascular diseases.**

---

# 📊 Dataset

Dataset used for training the model:

https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction

This dataset contains **11 clinical features** used to predict the likelihood of heart disease. :contentReference[oaicite:0]{index=0}

Example features include:

- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Cholesterol
- Maximum Heart Rate
- Oldpeak

---

# 🧠 Machine Learning Model

Model used:

**Logistic Regression**

Steps performed:

1. Data Cleaning
2. Feature Encoding
3. Exploratory Data Analysis
4. Model Training
5. Model Evaluation
6. Model Export using Joblib
7. Deployment with Streamlit

Saved model files:

```
models/
 ├── heart_model.pkl
 └── model_columns.pkl
```

---

# 🖼 Application Preview

Add screenshot here:

```
images/Screenshot.png
```

---

# 📂 Project Structure

```
HEART-DISEASE-PREDICTION
│
├── dataset
│   └── heart.csv
│
├── images
│   └── Screenshot.png
│
├── models
│   ├── heart_model.pkl
│   └── model_columns.pkl
│
├── notebook
│   └── heart_disease_prediction.ipynb
│
├── app.py
│
└── README.md
```

---

# 📦 Required Python Packages

```
streamlit
pandas
numpy
scikit-learn
joblib
plotly
fpdf
```

---

# ⚙ Installation

## 🪟 Windows

### 1 Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/heart-disease-prediction.git
```

### 2 Go to project folder

```bash
cd heart-disease-prediction
```

### 3 Install dependencies

```bash
pip install streamlit pandas numpy scikit-learn joblib plotly fpdf
```

### 4 Run the Streamlit App

```bash
streamlit run app.py
```

---

## 🐧 Linux

### 1 Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/heart-disease-prediction.git
```

### 2 Go to project folder

```bash
cd heart-disease-prediction
```

### 3 Install dependencies

```bash
pip3 install streamlit pandas numpy scikit-learn joblib plotly fpdf
```

### 4 Run the App

```bash
streamlit run app.py
```

Streamlit will start a **local web server** and open the application in your browser automatically. :contentReference[oaicite:1]{index=1}

---

# 🧑‍💻 Usage

1 Run the application

2 Enter patient medical details:

- Age
- Sex
- Chest Pain Type
- Blood Pressure
- Cholesterol
- Heart Rate

3 Click **Predict Heart Disease Risk**

4 The system will display:

- Risk meter
- Prediction probability
- Risk message

5 Download the **medical report in PDF format**

---

# 🚀 Future Improvements

- Deep Learning model integration
- Real-time hospital dataset support
- Doctor dashboard
- Cloud deployment
- Patient history tracking

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

---

<p align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,100:2c5364&height=170&section=footer&text=Thanks%20for%20Visiting%20My%20Profile!&fontSize=28&fontColor=ffffff&animation=twinkling&fontAlignY=65"/>
</p>
