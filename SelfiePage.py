import streamlit as st
import matplotlib.pyplot as pn
from PIL import Image

st.write("Welcome to the app from hell")

lunareadings = []
arrayver = []
linesperaxis = 1


quert = st.camera_input("Smile for the Camera!","1080p")


def grabby(img):
    imag = Image.open(img)
    imag.convert('RGB')
    p, q = imag.size
    for x in range(p):
        for y in range(q):
            r,g,b = imag.getpixel((x, y))
            do = (0.299 * r) + (0.587 * g) + (0.114 * b)
            if do < 0:
                do = 0
            lunareadings.append(do)
            y = y + 2
        x = x + 2
    return q

if quert is not None:
    linesperaxis = grabby(quert)


#lunaread = open("preset3.txt", "r")
#linesperaxis = int(lunaread.readline().rstrip("\n"))
#for line in lunaread:
#     k = float(line.rstrip("\n"))
#     lunareadings.append(k)
#print(lunareadings)
#lunaread.close()

k = int(len(lunareadings) / linesperaxis) + 1
m = 1
for i in range(k):
     p = []
     for j in range(linesperaxis):
          if (m < len(lunareadings)):
               p.append(lunareadings[m])
               m = m+1
          else:
               p.append(0)
     arrayver.append(p)

#print(arrayver)
#print(linesperaxis)

# Basic Pointify
xwidth = len(arrayver)
xSimp = []
yheight = linesperaxis
ySimp = []

print(linesperaxis)

xc = []
yc = []
ac = []


for i in range(linesperaxis):
     for j in range(xwidth):
          if arrayver[j][i] is not None:
               k = abs((arrayver[j][i]))
               ac.append(-k)
               xc.append(j)
               yc.append(linesperaxis - i)

plotty = pn.scatter(xc,yc,c=ac, s=10, cmap="magma")
plottycol = pn.colorbar(plotty)

pn.ylim(-0.50, linesperaxis + 0.5)
pn.xlim(-0.50, xwidth + 0.5)

st.pyplot(pn, False)