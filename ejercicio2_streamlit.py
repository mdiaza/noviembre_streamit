import streamlit as st

nombre=st.text_input('Ingrese su nombre')
edad=st.number_input('Ingrese su edad', min_value=0, max_value=90,step=1)
