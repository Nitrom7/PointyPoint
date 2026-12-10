import streamlit as st

st.title("Pointy Point")

home = st.Page("Homepage.py", title="Home")
fromselfie = st.Page("SelfiePage.py", title="Selfie Mode")
fromimage = st.Page("ImagePage.py", title="Image Mode")
fromtext = st.Page("TextPage.py", title="Text Mode")
imagetotext = st.Page("ImgtoTxt.py", title="Image to Text")

pg = st.navigation([home,fromselfie,fromimage, fromtext, imagetotext])

pg.run()
