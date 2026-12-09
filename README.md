# Diabetes Risk Prediction

A machine learning project that predicts diabetes risk using patient demographic and health data, with an interactive web interface built in Streamlit.

## Features Used
- `gender` Gender (`Female`, `Male`, `Other`)
- `age` Age in years
- `hypertension` High blood pressure (`0` = No, `1` = Yes)
- `heart_disease` Heart disease (`0` = No, `1` = Yes)
- `smoking_history` Smoking status (`never`, `No Info`, `current`, `former`, `ever`, `not current`)
- `bmi` Body Mass Index
- `HbA1c_level` Average blood sugar over 2–3 months
- `blood_glucose_level` Blood glucose level

## Model
Trained and compared classification models on ~100,000 records using Scikit-learn pipelines, selecting `HistGradientBoostingClassifier` saved as `diabetes_model.pkl`.

## How to Run Locally
1. Install required libraries
   `pip install streamlit pandas scikit-learn joblib`
2. Run the app
   `streamlit run app.py`

## Author
Mostafa Ahmed  
- GitHub httpsgithub.comMostafaAzaz  
- LinkedIn httpswww.linkedin.cominmostafa-ahmed-06a907366