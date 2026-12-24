import streamlit as st

st.title("Welcome to KT Malaysia")
st.subheader("Your one-stop solution for all your needs in Malaysia!")
st.write("Explore our services and find out how we can assist you in various aspects of life in Malaysia.")

#To show code on web App
st.code("import streamlit as st\n\nst.title('Welcome to KT Malaysia')\nst.subheader('Your one-stop solution for all your needs in Malaysia!')\nst.write('Explore our services and find out how we can assist you in various aspects of life in Malaysia.')")


#To show dataset on web App
import pandas as pd

dataet = pd.read_csv("FNSPID_FINAL_15_STOCKS_FINAL_PRICE_MODEL_READY_2016_2023.csv")

st.dataframe(dataet)


# To make form to take user input
import streamlit as st




name = st.text_input("Enter Your Name : ")
fname = st.text_input("Enter Your Father Name : ")
adr = st.text_input("Enter Your Text : ")
classdata = st.selectbox("Enter your Class:", (1,2,3,4,5,6,))


button = st.button("Done")
if button:
    st.markdown(f"""
Name    : {name}
Father Name : {fname}
Address : {adr} 
class : {classdata}""")
   