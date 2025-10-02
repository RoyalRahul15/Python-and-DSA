def bubble_sort(arr):
    n=len(arr)
    for passes in range(n):
        for j in range(0,n-1-passes):
            if (arr[j] > arr[j+1]):
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr

unsorted_list=[14,13,10,5,23,7]
sorted_list=bubble_sort(unsorted_list)
print(sorted_list)