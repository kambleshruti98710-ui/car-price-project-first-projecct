import streamlit as st
import pickle as pkl
import numpy as np
import pandas as pd

st.title("Car Price Predictor")

company = st.selectbox("Select company", ['Hyundai', 'Ford',     'Maruti',      'Skoda',   'Mahindra',
       'Audi',     'Toyota',    'Renault',      'Honda',     'Datsun',
 'Mitsubishi',       'Tata', 'Volkswagen',  'Chevrolet',       'Mini',
        'BMW',     'Nissan',  'Hindustan',       'Fiat',      'Force',
   'Mercedes',       'Jeep',      'Volvo'])

name = st.selectbox("Select name", ['Santro Xing', 'Grand i10', 'EcoSport Titanium',
              'Figo','Eon', 'EcoSport Ambiente','Suzuki Alto','Fabia Classic','Suzuki Stingray',
               'Elite i20','Logan','Sail 1.2','Manza','Etios G','Qualis','Quanto C4',
               'i20 Select','Getz','Fabia','Zest XM'])

year = st.number_input("Enter year", min_value=2000, max_value=2024, 
                       step=1)

kms_driven = st.number_input("Enter kilometers driven", 
                             min_value=10000, max_value=400000, 
                             step = 5000)

fuel_type = st.selectbox("Select fuel type", ["Petrol", "Diesel", ])

if st.button("Predict Price"):
    model = pkl.load(open("model.pkl", "rb+"))
    data = [[company, name, year, kms_driven, fuel_type]]
    columns = ['company', 'name', 'year', 'kms_driven', 'fuel_type']
    df = pd.DataFrame(data, columns=columns)
    st.write(df)
    result = model.predict(df)
    st.write("Predicted price:", round(result[0,0]))
