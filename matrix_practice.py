def print_matrix(matrix):
    for row in matrix:
        for item in row:
            print(item, end=" ")
        print()

def sum_of_matrix(matrix):
    total = 0
    for row in matrix:
        for item in row:
            total += item
    return total

def find_max_in_matrix(matrix):
    max_val = matrix[0][0]
    for row in matrix:
        for item in row:
            if item > max_val:
                max_val = item
    return max_val

def transpose_matrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(matrix[r][c])
        result.append(new_row)
    return result

def search_in_matrix(matrix, target):
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if matrix[r][c] == target:
                return (r, c)
    return (-1, -1)

# main stuff
if __name__ == "__main__":
    grid = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    print("Original Matrix:")
    print_matrix(grid)
    
    print("Sum:", sum_of_matrix(grid))
    print("Max:", find_max_in_matrix(grid))
    
    print("Transposed:")
    t_grid = transpose_matrix(grid)
    print_matrix(t_grid)
    
    print("Search for 5:", search_in_matrix(grid, 5))
    print("Search for 99:", search_in_matrix(grid, 99))
