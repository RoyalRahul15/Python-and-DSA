def bubble_sort(arr):
    n=len(arr)

    for j in range(n):
        if (arr[j]>arr[j+1]):
            arr[j],arr[j+1]=arr[j+1],arr[j]

unsorted_list=[14,13,10,5,23,7]
sorted_list=bubble_sort(unsorted_list)