lunareadings1 = []
arrayver1 = []
lunareadings2 = []
arrayver2 = []

lunaread = open("helpme1.txt", "r")
linesperaxis1 = int(lunaread.readline().rstrip("\n"))
for line in lunaread:
     k = float(line.rstrip("\n"))
     lunareadings1.append(k)
print(lunareadings1)
lunaread.close()

k = int(len(lunareadings1) / linesperaxis1) + 1
m = 0
for i in range(k):
     p = []
     for j in range(linesperaxis1):
          if (m < len(lunareadings1)):
               p.append(lunareadings1[m])
               m = m+1
          else:
               p.append(0)
     arrayver1.append(p)

lunaread = open("helpme2.txt", "r")
linesperaxis2 = int(lunaread.readline().rstrip("\n"))
for line in lunaread:
     k = float(line.rstrip("\n"))
     lunareadings2.append(k)
print(lunareadings2)
lunaread.close()

k2 = int(len(lunareadings2) / linesperaxis2) + 1
m = 0
for i in range(k2):
     p = []
     for j in range(linesperaxis2):
          if (m < len(lunareadings2)):
               p.append(lunareadings2[m])
               m = m+1
          else:
               p.append(0)
     arrayver2.append(p)


a = linesperaxis1 if linesperaxis1 > linesperaxis2 else linesperaxis2
b = k if k > k2 else k2

writer = open("helpme3.txt", "w")
writer.write(str(a) + "\n")

beep = []
for h in range(b):
    loop = []
    for j in range(a):
        val1 = arrayver1[h][j] if (h < k and j < linesperaxis1) else 0
        val2 = arrayver2[h][j] if (h < k2 and j < linesperaxis2) else 0
        
        pop = abs(val1 - 150) - abs(val2 - 150)
        loop.append(pop)
        writer.write(str(pop) + "\n")
    beep.append(loop)

writer.close()
