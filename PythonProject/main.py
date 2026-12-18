import random
import streamlit as st



if st.button("Your Awesome Random Number:"):
    num = random.randint(1, 10)
    st.balloons()
    st.title("Your number is " + str(num))
