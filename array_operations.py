def second_largest(arr):
    # second largest
    largest = float('-inf')
    second = float('-inf')
    
    for value in arr:
        if value > largest:
            second = largest
            largest = value
        elif value > second and value != largest: 
            second = value
            
    return second

def is_sorted(arr):
    # check if sorted
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]: 
            return False
    return True

def count_pairs(arr, target):
    # count pairs with sum
    count = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target: 
                count += 1
    return count

def shift_left(arr, pos):
    # shift left
    n = len(arr)
    pos = pos % n
    # slicing makes this super easy in python
    return arr[pos:] + arr[:pos]

def find_missing(arr, n):
    # find missing number
    expected = n * (n + 1) // 2
    actual = sum(arr)
    return expected - actual

def remove_duplicates(arr):
    # remove duplicates from sorted
    if not arr: 
        return []
    
    unique = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] != arr[i - 1]:
            unique.append(arr[i])
            
    return unique

# main stuff
if __name__ == "__main__":
    a = [12, 35, 1, 10, 34]
    print("second largest:", second_largest(a))

    b = [10, 20, 30]
    c = [10, 30, 20]
    print("is sorted b:", is_sorted(b))
    print("is sorted c:", is_sorted(c))

    d = [1, 5, 7, -1, 5]
    print("pairs with sum 6:", count_pairs(d, 6))

    e = [1, 2, 3, 4, 5]
    print("before shift:", e)
    e = shift_left(e, 2)
    print("after shift: ", e)

    f = [1, 2, 4, 5, 6]
    print("missing number:", find_missing(f, 6))

    g = [1, 1, 2, 2, 3, 4, 4, 5]
    g_unique = remove_duplicates(g)
    print("unique:", g_unique)
