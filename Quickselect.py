def quickselect(a, k): # Where a is our list, k-th smallest element.
    n=len(a)
    pivot = a[0]
    smaller, larger = [], []
    for i in range(1, n):
        x = a[i]
        if x<pivot:
            smaller.append(x)
        else:
            larger.append(x)
    if k<=len(smaller):
        return quickselect(smaller,k) # Go left
    if k==len(smaller)+1: # Found k-th value
        return pivot
    return quickselect(larger,k-len(smaller)-1) # Go right
