import streamlit as st
import joblib
import numpy as np

model=joblib.load("medical_cost_model.pkl")

st.title('Medical Cost Estimator')

#User Inputs
age=st.number_input('Age',18,100,30)
bmi=st.number_input('BMI',10.0,50.0,25.0)
children=st.number_input('Number of children',0,10,0)
sex_male=st.selectbox('Sex',['Male','Female'])
smoker_yes=st.selectbox('Smoker',['No','Yes'])
region=st.selectbox('Region',['northeast','northwest','southeast','southwest'])

# Convert inputs to model format

sex_male=1 if sex_male=='Male' else 0
smoker_yes=1 if smoker_yes=='Yes' else 0
region_encoded=[
  1 if region=='northwest' else 0,
  1 if region=='southeast' else 0,
  1 if region=='southwest' else 0,
]

features=np.array([[age,bmi,children,sex_male,smoker_yes] + region_encoded])

# Predict
if st.button('Estimate Cost'):
  prediction=model.predict(features)[0]
  st.success(f"Estimate Medical Cost: {prediction:,.2f}")