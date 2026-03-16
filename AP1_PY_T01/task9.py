def inputCoefs(x):
    coefs=[]
    for i in range(0, x):
        coef=float(input())
        coefs.append(coef)
    return coefs

def worker(coefs, x, t):
    result=0.0
    for i in range(x):
        n=x-i
        result+=n*coefs[i]*(t**(n-1))
    return result

def main():
    x, t=input().split()
    x=int(x)
    t=float(t)
    coefs=inputCoefs(x)
    result=worker(coefs, x, t)
    print(f"{result:.3f}")

main()