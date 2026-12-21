class StudentManager:
    def __init__(self):
        self.names = []
        self.scores = []

    def add_student(self, name, score):
        self.names.append(name)
        self.scores.append(score)


if __name__ == "__main__":
    manager = StudentManager()
    manager.add_student("Ali", 85)
    print("Students:", manager.names)
    print("Scores:", manager.scores)
