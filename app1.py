import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open("sales_prediction_model.pkl", "rb"))

st.title("Sales Prediction Model")

tv = st.number_input("TV Advertising Budget")
radio = st.number_input("Radio Advertising Budget")
newspaper = st.number_input("Newspaper Advertising Budget")

if st.button("Predict Sales"):
    input_data = pd.DataFrame({
        "TV": [tv],
        "Radio": [radio],
        "Newspaper": [newspaper]
    })

    prediction = model.predict(input_data)
    st.success(f"Predicted Sales: {prediction[0]:.2f}")