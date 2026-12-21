class StudentManager:
    def __init__(self):
        self.names = []
        self.scores = []

    def add_student(self, name, score):
        self.names.append(name)
        self.scores.append(score)

    def show_students(self):
        for i in range(len(self.names)):
            print(self.names[i], "->", self.scores[i])

    def get_average(self):
        total = 0
        for score in self.scores:
            total += score
        return total / len(self.scores)

    def find_student(self, name):
        for i in range(len(self.names)):
            if self.names[i] == name:
                return self.scores[i]
        return -1

    def get_highest(self):
        highest = self.scores[0]
        for score in self.scores:
            if score > highest:
                highest = score
        return highest


if __name__ == "__main__":
    manager = StudentManager()
    manager.add_student("Ali", 85)
    manager.add_student("Sara", 92)
    manager.add_student("John", 70)
    manager.show_students()
    print("Average:", manager.get_average())
    print("Sara score:", manager.find_student("Sara"))
    print("Bob score:", manager.find_student("Bob"))
    print("Highest:", manager.get_highest())
