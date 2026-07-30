def bubble_sort(a):
    n = len(a)

    for i in range(n):
        swap = False

        for j in range(0,n-i-1):

            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swap = True

        if swap == False:
            break


a = [12,93,23,84,20,45,8,63]
print("Original Array =",a)
bubble_sort(a)
print("Sorted Array =",a)