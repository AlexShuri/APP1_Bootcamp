#Разделяем введенное число на элементы списка
def translateFromList(number):
    return list(map(int, str(number)))
#Переворачиваем список для проверки на палиндром
def coupList(oneList):
    return oneList[::-1]

number=int(input())
if number >= 0:
    oneList=translateFromList(abs(number))
    twoList=coupList(oneList)
    print(oneList==twoList)
else:
    print(False)