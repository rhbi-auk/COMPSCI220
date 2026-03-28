def h_partition(a):
    pivot = a[0]
    ismall = 0 # a[1...issmall] is < pivot
    ilarge = len(a)-1 # a[ilarge...n] is >= pivot
    while True:
        ismall += 1
        while ismall < ilarge and a[ismall] < pivot:
            ismall += 1
        ilarge -= 1
        while ismall < ilarge and a[ilarge] >= pivot:
            ilarge -= 1
        if ismall < ilarge: # Found a swap pair
            a[ismall],a[ilarge] = a[ilarge],a[ismall]
        else:
            ismall -= 1
            a[ismall],a[0] = a[0],a[ismall] # Swap pivot
            return a[:ismall],[a[ismall]], a[ismall+1:]