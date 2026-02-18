#Classroom Performance Tracker
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0
def calculate_averages(students_dict):
    averages = {}
    for name, marks in students_dict.items():
        student = Student(name, marks)
        averages[name] = round(student.average(), 2)
    return averages
def find_top_performer(averages):
    return max(averages, key=averages.get) if averages else None
def main():
    students = {
        "Sheela": [85, 78, 92],
        "Sneha": [88, 79, 95],
        "Aishwarya": [70, 75, 80]
    }
    averages = calculate_averages(students)
    top_student = find_top_performer(averages)
    print("Average Marks:", averages)
    print("Top Performer:", top_student)
if __name__ == "__main__":
    main()