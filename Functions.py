
def sum_total(exp):
    total = 0
    for item in exp:
        total = total+item
    return total

A= [10,20,30]
B=[45,65,25]

A_total = sum_total(A)
B_total = sum_total(B)

print(A_total)
print(B_total)


def sum(a,b):
    tot = a+b 
    return tot

n= sum(5,6)
print(n)