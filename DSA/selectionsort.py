def selection_sort(arr):
    n=len(arr)
    min_index=0
    for j in range(1,n):
        if arr[j]<arr[min_index]:
            min_index=j
    arr[0],arr[min_index]=arr[min_index],arr[0]
    return arr

unsorted_list=[12,25,11,34,90,22]
print(selection_sort(unsorted_list))
