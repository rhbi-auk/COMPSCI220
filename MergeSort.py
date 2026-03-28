def merge(a,b):
    m = len(a)
    n = len(b)
    i = 0 # first position of list a
    j = 0 # first position of list b
    output = []
    while i < m and j < n: # While both lists are not empty...
        if a[i] < b[j]: # element in list a is smaller...
            output.append(a[i])
            i += 1
        else: # element in list b is smaller...
            output.append(b[j])
            j += 1
        return output + a[i:] + b[j:] # Append whatever remains from either list to sorted output

def mergesort(a):
    n = len(a)
    if n <= 1: return a # Base case: List has 0 or 1 elements. No more splitting needed
    a1 = a[:n//2] # Left half
    a2 = a[n//2:] # Right half
    a1 = mergesort(a1) # Recursive call for left half
    a2 = mergesort(a2) # Recursive call for right half
    return merge(a1, a2) # Begin the merge process of all sublists