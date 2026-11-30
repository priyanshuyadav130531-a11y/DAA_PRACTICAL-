arr = []
print("Enter the number of elements in the array:")
n = int(input())
print("Enter the elements of the array:")
for _ in range(n):
    arr.append(int(input()))

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]
        merge_sort(left_half)
        merge_sort(right_half)
        i=j=k=0
        