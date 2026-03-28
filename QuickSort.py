def partition(a):
    pivot = a[0] # This example uses first element as the pivot
    smaller, larger = [], []
    for x in a[1:]: # 1: is essential as we are not comparing the pivot with itself
        if x<pivot:
            smaller.append(x)
        else: # If x is EQUAL OR LARGER
            larger.append(x)
    return smaller, [pivot], larger

def quicksort(a):
    if len(a) <=1: 
        return a # Trivially sorted
    smaller, equal, larger = partition(a)
    smaller = quicksort(smaller) # Continuously partition smaller and larger.
    larger = quicksort(larger)
    return smaller + equal + larger


