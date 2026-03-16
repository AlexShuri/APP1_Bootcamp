#Ввод координат первого вектора
xOne, yOne, zOne=map(float, input().split())
#Ввод координат второго вектора
xTwo, yTwo, zTwo=map(float, input().split())
#Считаем скалярное произведение
result=(xOne*xTwo)+(yOne*yTwo)+(zOne*zTwo)
print(result)