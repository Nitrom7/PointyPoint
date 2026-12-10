import streamlit as st

st.write("Homepage: Whatcha using today?")

"You can click the sidebar to navigate the app, because the buttons made me want to cry. Have fun!"
"Update: I figured out the Buttons YAY!"

c1, c2, c3 = st.columns(3)
with c1:
    if st.button("Selfie Mode"):
        st.switch_page("SelfiePage.py")

with c2:
    if st.button("Image Mode"):
        st.switch_page("ImagePage.py")

with c3:
    if st.button("Text Mode"):
        st.switch_page("TextPage.py")