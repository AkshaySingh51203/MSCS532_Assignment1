# Assignment 1
# Insertion Sort in Descending Order

def insertion_sort_desc(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


numbers = [12, 5, 8, 19, 3, 15, 7]

print("Original Array:")
print(numbers)

insertion_sort_desc(numbers)

print("\nSorted Array (Descending):")
print(numbers)