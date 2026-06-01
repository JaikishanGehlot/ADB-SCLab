from concurrent.futures import ThreadPoolExecutor

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    with ThreadPoolExecutor(max_workers=2) as executor:
        left = executor.submit(merge_sort, arr[:mid])
        right = executor.submit(merge_sort, arr[mid:])

        left = left.result()
        right = right.result()

    return merge(left, right)

arr = [5, 3, 4, 6, 1, 2, 7, 9, 8]

print("Before Sorting:", arr)
sorted_arr = merge_sort(arr)
print("After Sorting :", sorted_arr)