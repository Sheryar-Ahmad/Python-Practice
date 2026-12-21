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


if __name__ == "__main__":
    manager = StudentManager()
    manager.add_student("Ali", 85)
    manager.add_student("Sara", 92)
    manager.show_students()
