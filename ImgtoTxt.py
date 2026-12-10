import streamlit as st
from PIL import Image
import numpy as pn
import io as iop

st.write("Welcome to the app from hell")

lunareadings = []
peown = 1
quert = st.file_uploader("Image to process", "image/jpeg")

def grabby(img):
    imag = Image.open(img)
    imag.convert('RGB')
    p, q = imag.size
    lunareadings.append(q)
    for x in range(p):
        for y in range(q):
            r,g,b = imag.getpixel((x, y))
            do = (0.299 * r) + (0.587 * g) + (0.114 * b)
            if do < 0:
                do = 0
            lunareadings.append(int(do))
            y = y + 2
        x = x + 2
    return q

if quert is not None:
    peown = grabby(quert)

filetosend = iop.BytesIO()
pn.savetxt(filetosend, lunareadings, delimiter="\n")
filetosend.seek(0)

st.download_button("Download", data=filetosend, file_name="ProcessedText.txt", mime="text/txt")