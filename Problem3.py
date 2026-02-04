#problem 3

def merge(left, right):
    if not len(left):
        return left
    if not len(right):
        return right
    
    result = []
    right_index = 0
    left_index = 0
    total = len(left) + len(right)
    while len(result) < total:
        if left[left_index] < right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1
        if left_index == len(left):
            result.extend(right[right_index:])
            break
        if right_index == len(right):
            result.extend(left[left_index:])
            break
    return result

def merge_sort(data):
    if len(data) < 2:
        return data
    
    mid = len(data)//2
    left = merge_sort(data[0:mid])
    right = merge_sort(data[mid:])
    
    merged = merge(left, right)
    return merged

def shell_to_crab(shells, crabs):
    sorted_shells = merge_sort(shells)
    sorted_crabs = merge_sort(crabs)
    i = len(sorted_crabs) - 1
    while i > 0:
        if sorted_shells[i] > sorted_crabs[i]:
            i -= 1
            continue
        else:
            return False
    return True