from itertools import filterfalse


def inputString():
    return input()

def checkChar(value):
    try:
        value = float(value)
    except ValueError:
        return False
    return True

def checkZnak(xx):
    if xx[0]=='-':
        return -1
    else:
        return 1

def tr(value_list, check_znak):
    flag=0
    flaf=False
    result=0
    for element in value_list:
        if element=='.' and flaf==False:
            flaf=True
        if flaf==True and element!='.':
            flag+=1
        if '0'<=element<='9':
            result=result*10+(ord(element)-ord('0'))
    if flaf==True:
        result=result/(10**flag)
    return result*check_znak

def main():
    value=inputString()
    if checkChar(value):
        value_list=list(value)
        check_znak=checkZnak(value_list)
        result=tr(value_list,check_znak)
        print("{:.3f}".format(result*2))
    else:
        print("Error")



main()