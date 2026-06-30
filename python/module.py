def simpleInterest(p,t,r):
    return (p+t+r)/100

def compondInterest(p,t,r):
    return (p((1+r/100)**t)-p)

if __name__=="__main__":
    p=float(input("Enter principle "))
    t=float(input("Enter time "))
    r=float(input("rate "))
    print(f'Simple interest is {simpleInterest(p,t,r):.3f}')
    print(f'Compound interest is {compondInterest(p,t,r):.3f}')
