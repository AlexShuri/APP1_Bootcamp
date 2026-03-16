from itertools import count


def inputOne():
    return int(input())

def coutElement(user_input):
    count=0
    for element in user_input:
        count=count+1
    return count

def inputStr(x):
    user_input=set()
    for _ in range (1,x+1):
        u_input=int(input())
        user_input.add(u_input)
    count=coutElement(user_input)
    return count

def main():
    x=inputOne()
    count=inputStr(x)
    print(count)

main()