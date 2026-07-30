def bubble_sort(arr):
    n = len(arr)

    for i in range(n):

        for j in range(0,n-i-1):

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

a = [12,93,23,84,20,45,8,63]
print("Original Array -",a)
bubble_sort(a)
print("Sorted Array -",a)