import math;
import matplotlib.pyplot as pn;
linesperaxis = 3
imuFeed = []
servofeedx = []
servofeedy = []
lunareadings = []
arrayver = []

imureads = open("DummyText.txt", "r")
imurate = 3
imuConst = math.pow(imurate, -1)

for line in imureads:
     k = float(line.rstrip("\n"))
     imuFeed.append(k)

print(imuFeed)
imureads.close()

servoreadx = open("DummyText.txt", "r")
servoXrate = 3
servoXConst = math.pow(servoXrate, -1)

for line in servoreadx:
     k = float(line.rstrip("\n"))
     servofeedx.append(k)
print(servofeedx)
servoreadx.close()

servoready = open("DummyText.txt", "r")
servoYrate = 3
servoYConst = math.pow(servoYrate, -1)
          
for line in servoready:
     k = float(line.rstrip("\n"))
     servofeedy.append(k)
print(servofeedy)
servoready.close()

lunaread = open("IsolatedMargins.txt", "r")
lunaRate = 3
lunaConst = math.pow(servoYrate, -1)
linesperaxis = int(lunaread.readline().rstrip("\n"))
for line in lunaread:
     k = float(line.rstrip("\n"))
     lunareadings.append(k)
print(lunareadings)
lunaread.close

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

print(arrayver)
print(linesperaxis)

# Basic Pointify
xwidth = len(arrayver)
xSimp = []
yheight = linesperaxis
ySimp = []

print(linesperaxis)
l = 0

for i in range(linesperaxis):
     for j in range(xwidth):
          if arrayver[j][i] is not None:
               k = abs((arrayver[j][i]) / 300)
               if k <= 0:
                    k = 0
               if k > 1:
                    k = 1

              # if k <= 0.25:
              #      col = "skyblue"
              # elif k > 0.75:
              #      col = "midnightblue"
              # else:
              #      col = "blue"

               pn.plot(j, (linesperaxis - i), marker = 'o', color = "red", markersize = 3, alpha = k)
               l = l + 1
               print(l)

pn.ylim(-0.50, linesperaxis + 0.5)
pn.xlim(-0.50, xwidth + 0.5)

pn.show()