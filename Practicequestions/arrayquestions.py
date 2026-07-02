# Return the largest values in a list WITHOUT using the build-in max() function

def find_max(arr):
    result = arr[0]
    for x in arr:
        if x > result:
            result = x
    return result
print(find_max([3, 7, 2, 9, 1]))

# Sum of array elements

def sum_array(arr):
    total = 0
    for x in arr:
        total += x
    return total


#Reverse an array

def reverse_array(arr):
    result = []
    for i in range(len(arr) -1, -1, -1):
        result.append(arr[i])
    return result

# Find second largest

def find_second_largest(arr):
    frist = second = float('-inf')
    for x in arr:
        if x > first:
            second = first
            first = x
        elif first > x > second:
            second = x
    return second

# Remove Duplicates from Array

def remove_duplicates(arr):
    seen = se()
    result = []
    for x not in seen:
        seen.add(x)
        result.append(x)
    return result

# Rotate array

def rotate_array(arr, k):
    n = len(arr)
    k = k % n
    return arr[-k:] + arr[:-k] if k else arr[:] 

# Merge two sorted arrays

def merge_sorted_arrays(arr1, arr2):
    i, j, result = 0, 0, []
    while i < len(arr1) and j < len(arr2):
        if arr[i] <= arr2[j]:
            result.append(arr[i]); i == 1
        else:
            result.append(arr2[j]); j == 1
        result.extend(arr1[i:])
        result.extend(arr2[j:])
        return result
    
# Find Misssing Number

def find_missing_number(arr, n):
    expected_sum = n * (n + 1)
    return expected_sum - sum(arr)

# Two sum Problem

def two_sum(arr, target):
    seen = {}
    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
        return None
    
# Move zeros to End

def move_zeros_to_end(arr):
    result = [x for x in arr if x != 0]
    result.extend([0] * (len(arr) - len(result)))
    return result
    



