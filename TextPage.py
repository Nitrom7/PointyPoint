import streamlit as st
import matplotlib.pyplot as pn
from PIL import Image

st.write("Welcome to the app from hell")

lunareadings = []
arrayver = []
linesperaxis = 1

quert = st.file_uploader("Text to process", "text")

if quert is not None:
    skewskew = quert.getvalue().decode("utf-8").splitlines()
    if skewskew:
        linesperaxis = int(skewskew[0].strip())
        for skew in skewskew:
            k = float(skew.strip())
            lunareadings.append(k)
print(lunareadings)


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