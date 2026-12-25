def create_hall(rows, cols):
    hall = []
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append("O")
        hall.append(row)
    return hall

def show_hall(hall):
    print("\n--- SCREEN ---")
    for r in range(len(hall)):
        line = "Row " + str(r + 1) + ": "
        for c in range(len(hall[r])):
            line += hall[r][c] + " "
        print(line)
    print("--------------\n")

def book_seat(hall, row, col):
    r = row - 1
    c = col - 1
    if r < 0 or r >= len(hall) or c < 0 or c >= len(hall[0]):
        print("Invalid seat position.")
        return False
    if hall[r][c] == "X":
        print("Seat already booked.")
        return False
    hall[r][c] = "X"
    print("Seat booked at row", row, "col", col)
    return True

def cancel_seat(hall, row, col):
    r = row - 1
    c = col - 1
    if r < 0 or r >= len(hall) or c < 0 or c >= len(hall[0]):
        print("Invalid seat position.")
        return False
    if hall[r][c] == "O":
        print("Seat is not booked.")
        return False
    hall[r][c] = "O"
    print("Seat cancelled at row", row, "col", col)
    return True

def count_available(hall):
    count = 0
    for row in hall:
        for seat in row:
            if seat == "O":
                count += 1
    return count


if __name__ == "__main__":
    hall = create_hall(4, 5)

    show_hall(hall)

    book_seat(hall, 1, 2)
    book_seat(hall, 2, 3)
    book_seat(hall, 1, 2)

    cancel_seat(hall, 2, 3)
    book_seat(hall, 2, 3)

    show_hall(hall)
    print("Available seats:", count_available(hall))
