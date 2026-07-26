import streamlit as st 

st.title("🩺 Diabetes Prediction System")

st.markdown("""
<div style='background-color:#E3F2FD;
            padding:15px;
            border-radius:10px;
            border-left:6px solid #1976D2;'>
<h3 style='color:#0D47A1; margin:0;'>
🩺 Diabetes Prediction System
</h3>
<p style='color:#333; margin-top:8px;'>
This model predicts the likelihood of diabetes based on the provided health information.
The prediction is for educational purposes only and is <b>not 100% accurate</b>. Please consult a healthcare professional for medical advice.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<h3>Please Provid Correct Informations.</h3>
<h6>Note: Garbage in , Garbage out.</6>
""", unsafe_allow_html=True)
st.info("""
Likes Age (e.g. 24),
BMI (e.g. 25.6),
Gender,
Blood Pressure,
Glucose Level,
Insulin,
Skin Thickness,
Pregnancies,
"""
)

user_age = int(st.number_input("Enter you age: ",min_value=1, max_value=70,value=18,step=1))
user_gender = st.radio("select your gender : ",("Female","male","other"))
if user_gender == "Female":
    Pregnancies = st.number_input("Enter Pregnancies ", min_value=0, max_value=20, value=1,step=1)
elif user_gender == 'male' or user_gender == 'other':
            Pregnancies = "0"
user_BMI = st.radio("Choose correct one: ",['I know my BMI',"I don't know my BMI"])
if user_BMI == "I don't know my BMI":
    st.markdown("""<h5> Enter Your AGE and HEIGHT To calculate BMI </h5>""", unsafe_allow_html=True)
    user_height = st.number_input("Heights in Feet",min_value=1.5, max_value=8.5,value=5.3,step=0.1)
    user_weight = st.number_input("Weights in kg",min_value=1.5, max_value= 100.0,value=56.0,step=1.0)
    user_bmi = user_weight / (((user_height/3.28))**2)
    st.write("Your BMI is ", f"{user_bmi:.2f}")
else:
    user_bmi = st.number_input("Enter your BMI:")

user_glucose = st.number_input("Glucose level:",min_value=40.0,max_value=150.0,value=72.0,step=5.1) 
user_BloodPressure = st.number_input("BloodPressure:",min_value=50.0,max_value=200.0,value=139.56,step=3.0)
user_hba1c = st.number_input("HbA1c test values:",min_value=2.0,max_value=6.0,value=5.04,step=0.1)
user_LDL = st.number_input("LDL ( Low-Density Lipoprotein \{ Is Bad Cholesterol \} ):", min_value=40.0,max_value=100.0,value=97.96,step=1.0)
user_HDL = st.number_input("HDL ( High-Density Lipoprotein \{ Is Good Cholesterol \} ):", min_value=40.0,max_value=100.0,value=97.96,step=1.0)
user_Triglycerides = st.number_input("Triglycerides:",min_value=90.0,max_value=1000.0,value=(user_HDL+user_LDL),step=5.0)
user_WaistCircumference = st.number_input("Waist Circumference:",min_value=25.0,max_value=50.0,value=41.0,step=1.0)
user_HipCircumference = st.number_input("Hip Circumference:",min_value=50.0,max_value=150.0,value=99.0,step=0.5)
user_WHR = st.number_input("WHR (waist-to-hip ratio:)",min_value=0.0,max_value=2.0,value=(user_WaistCircumference / user_HipCircumference),step=0.5)
user_FamilyHistory = st.number_input("Family History:",min_value=0,max_value=20,value=0,step=1)
user_DietType = st.number_input("DietType:",min_value=0,max_value=5,value=0,step=1)
user_Hypertension = st.number_input("Hypertension",min_value=0,max_value=5,value=0,step=1)
user_MedicationUse = st.number_input("MedicationUse:",min_value=0,max_value=2,value=1,step=1)

#Load the Predict Model in Streamlit
from predictingModel import model
import joblib
model = joblib.load("diabetes_model.pkl")
prediction = model.predict([[
    int(user_age),
    int(Pregnancies),
    float(user_bmi),
    float(user_glucose),
    float(user_BloodPressure),
    float(user_hba1c),
    float(user_LDL),
    float(user_HDL),
    float(user_Triglycerides),
    float(user_WaistCircumference),
    float(user_HipCircumference),
    float(user_WHR),
    int(user_FamilyHistory),
    int(user_DietType),
    int(user_Hypertension),
    int(user_MedicationUse)
]])

btn_check = st.button("Check")
if btn_check:
    if prediction[0] == 1:
        st.write("According to you information you have Diabetes")
    else:
        st.write("According to you information you don't have Diabetes")
