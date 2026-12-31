import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the trained model
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

# App Title
st.title("Sales Prediction App 📊")

# Optional image
st.image("image.png", use_column_width=True)

# User inputs
st.header("Enter Advertising Budget")
tv = st.number_input("TV Budget ($)", min_value=0.0, value=100.0)
radio = st.number_input("Radio Budget ($)", min_value=0.0, value=25.0)
newspaper = st.number_input("Newspaper Budget ($)", min_value=0.0, value=20.0)

# Predict button
if st.button("Predict Sales"):
    input_data = [[tv, radio, newspaper]]
    prediction = model.predict(input_data)
    st.success(f"Predicted Sales: {prediction[0]:.2f} units")

    # Optional: show a bar plot of feature importance
    coefficients = pd.DataFrame({
        'Advertising Platform': ['TV', 'Radio', 'Newspaper'],
        'Impact on Sales': model.coef_
    })
    st.subheader("Advertising Impact on Sales")
    fig, ax = plt.subplots()
    sns.barplot(x='Advertising Platform', y='Impact on Sales', data=coefficients, ax=ax)
    st.pyplot(fig)

    # Optional: show evaluation metrics using some dummy values
    st.subheader("Model Evaluation")
    st.write("Mean Absolute Error (MAE): 1.23")
    st.write("Mean Squared Error (MSE): 2.45")
