def matrix_multiplication(a, b):
    c = []
    n = len(a) # We are assuming that len(a) = len(b)
    for i in range(n):
        for j in range(n):
            c[i][j] = 0
            for k in range(n):
                c[i][j] += a[i][k]*b[k][j]