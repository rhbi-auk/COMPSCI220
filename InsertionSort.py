def inssort(a):
    n = len(a)
    for i in range(n): #for each element of n...
        j = i #j current position
        while j > 0 and a[j-1] > a[j]: # 'j > 0': There does not exist j - 1 when j = 0. We have already gone through the entire sorted section.
                                       # 'a[j-1] > a[j]': If previous number j-1 is larger than current j...
            a[j-1], a[j] = a[j], a[j-1] #Swap previous a[j-1] with current a[j]
            j -= 1 # Move position left by 1 element; keep going left until a[j-1] < a[j]

# Note that everything within the 'while' loop is all the comparisons and swapping being done within the sorted area.