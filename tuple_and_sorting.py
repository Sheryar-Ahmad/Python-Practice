def get_min_max(nums):
    smallest = min(nums)
    largest = max(nums)
    return (smallest, largest)

def swap_values(a, b):
    return (b, a)

def sort_students_by_score(students):
    sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
    return sorted_students

def get_top_student(students):
    top_student = max(students, key=lambda x: x[1])
    return top_student

def count_coordinates(points):
    counts = {}
    for point in points:
        if point in counts:
            counts[point] += 1
        else:
            counts[point] = 1
    return counts

# main stuff
if __name__ == "__main__":
    numbers = [45, 12, 89, 33, 7]
    print("Min and Max:", get_min_max(numbers))
    
    x = 10
    y = 20
    x, y = swap_values(x, y)
    print("Swapped:", x, y)
    
    class_data = [("Ali", 85), ("Sara", 92), ("John", 78), ("Mia", 95)]
    
    print("Sorted by score:")
    for name, score in sort_students_by_score(class_data):
        print(name, score)
        
    print("Top student:", get_top_student(class_data))
    
    coords = [(0, 0), (1, 2), (0, 0), (3, 4), (1, 2), (0, 0)]
    print("Coordinate counts:", count_coordinates(coords))
