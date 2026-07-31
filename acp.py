def bubble_sort(arr,l):
    for i in range(l):
        for j in range(0,l-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

def bubble_sort(a,l):
    for i in range(l):
        swap = False
        for j in range(0,l-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swap = True
        if swap == False:
            break



print('BUBBLE SORT ACP')
print("\n\n\n1. Normal Bubble Sort ")
a1 = []
l1 = int(input("\nEnter the length of array :"))

for i in range(l1):
    e1 = int(input("Enter a integer element :"))
    a1.append(e1)

print("Original Array -",a1)
bubble_sort(a1,l1)
print("Sorted Array -",a1)

print("\n\n\n2. Optimized Bubble Sort ")
a2 = []
l2 = int(input("\nEnter the length of array :"))

for i in range(l2):
    e2 = int(input("Enter a integer element :"))
    a2.append(e2)

print("Original Array =",a2)
bubble_sort(a2,l2)
print("Sorted Array =",a2)