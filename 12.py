def maximum (a,b,c):
    if a>b and a>c:
        return a
    elif b>c and b>a:
        return b
    elif c>a and c>b:
        return c
    else:
        print("error")
def minimum(a,b,c):
    if a<b and a<c:
        return a
    elif b>c and b>a:
        return b
    elif c>a and c>b:
        return c
    else:
        print("error")


def average(a,b,c):
    average=(a+b+c)/3
    return average



a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
print(maximum(a,b,c))
print(minimum(a,b,c))
print(average(a,b,c))