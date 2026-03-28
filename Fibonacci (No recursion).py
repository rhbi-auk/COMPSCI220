def fib(n):
    a = [1] * (n+1)
    for i in range(2, n+1):
        a[i] = a[i-2] + a[i-1] #wow!!! no recursion!!!
    return a[n]