def filter_by_department(employees, dept):
    result = []
    for emp in employees:
        if emp["department"] == dept:
            result.append(emp)
    return result

def sort_by_salary(employees, descending=True):
    return sorted(employees, key=lambda x: x["salary"], reverse=descending)

def average_salary(employees):
    if not employees:
        return 0
    total = 0
    for emp in employees:
        total += emp["salary"]
    return total / len(employees)

def group_by_department(employees):
    grouped = {}
    for emp in employees:
        dept = emp["department"]
        if dept not in grouped:
            grouped[dept] = []
        grouped[dept].append(emp["name"])
    return grouped

def highest_paid_employee(employees):
    if not employees:
        return None
    return max(employees, key=lambda x: x["salary"])


if __name__ == "__main__":
    staff = [
        {"name": "Ali", "department": "IT", "salary": 85000},
        {"name": "Sara", "department": "HR", "salary": 60000},
        {"name": "John", "department": "IT", "salary": 92000},
        {"name": "Mia", "department": "Finance", "salary": 75000},
        {"name": "Zara", "department": "HR", "salary": 65000}
    ]

    it_staff = filter_by_department(staff, "IT")
    print("IT Staff:", [e["name"] for e in it_staff])

    sorted_staff = sort_by_salary(staff)
    print("\nSorted by Salary (High to Low):")
    for e in sorted_staff:
        print(f"  {e['name']:<6} | {e['department']:<8} | ${e['salary']}")

    print("\nAverage Salary:", average_salary(staff))

    grouped = group_by_department(staff)
    print("\nGrouped by Department:")
    for dept, names in grouped.items():
        print(f"  {dept}: {names}")

    top_earner = highest_paid_employee(staff)
    print(f"\nHighest Paid: {top_earner['name']} (${top_earner['salary']})")
