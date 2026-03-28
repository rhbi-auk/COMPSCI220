def findmax(a):
    n = len(a)
    maxi = 0
    for i in range(1, n):
        if a[i] > a[maxi]: maxi = i
    return maxi

def selsort(a):
    n = len(a)
    for i in reversed(range(n)):
        j = findmax(a[0:i+1])
        a[i],a[j] = a[j],a[i]