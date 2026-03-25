# Selection Sort

def selection_sort(arr):
    n = len(arr)
    
    for i in range(n):
        min_index = i
        
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        
        # swap
        arr[i], arr[min_index] = arr[min_index], arr[i]


arr = [2, 5, 1, 4, 6, 8, 10]
selection_sort(arr)
print(arr)