import streamlit as st
import pickle
from PIL import Image

def main():
    st.title(":red[Diabetics Prediction]")
    img=Image.open('dia.jpg')
    st.image(img,width=800)
    Pregnency=st.text_input("Number of Pregnancies: ","Input")
    Glucose=st.text_input("Glucose Level (mg/dL): ")
    Pressure=st.text_input("Blood Pressure (mm Hg): ")
    Skin=st.text_input("Skin Thickness (mm): ")
    Insulin=st.text_input("Insulin Level (µU/mL): ")
    BMI=st.text_input("Body Mass Index (BMI): ")
    DPF=st.text_input("Diabetes Pedigree Function: ")
    age=st.text_input("Age (years): ")

    features=[Pregnency,Glucose,Pressure,Skin,Insulin,BMI,DPF,age]
    scaler=pickle.load(open('diabetic_scaler.sav','rb'))
    model=pickle.load(open('diabetic_model.sav','rb'))
    pred=st.button("Predict")

    if pred:
        result=model.predict(scaler.transform([features]))
        if result == 0:
            st.write("Person will not suffer from dibetic problem")
        else:
            st.write('Person will suffer from dibetic problem')


main()