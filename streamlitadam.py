import streamlit as st
c1 , c2 , c3 = st.columns(3)
with c1 :
    name = st.text_input("enter your name:")
with c2 :
    age = st.slider("age:" , 0, 100)
with c3:
    mark = st.number_input("enter a gpa:")

s1 ,s2 =st.columns(2)
with s1:
    email = st.text_input("enter your email:")


image = st.sidebar.image("C:/Users/Pc SToRe/Downloads/Chess+Match+-+Human+vs+AI.webp")