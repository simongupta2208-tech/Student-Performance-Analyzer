import csv

class Student:
    def __init__(self, student_id, name, python, sql, excel, power_bi):
        self.student_id = student_id
        self.name = name
        self.python = int(python)
        self.sql = int(sql)
        self.excel = int(excel)
        self.power_bi = int(power_bi)

    def total_marks(self):
        return self.python + self.sql + self.excel + self.power_bi

    def average_marks(self):
        return self.total_marks() / 4

    def grade(self):
        avg = self.average_marks()
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "D"

    def performance_status(self):
        if self.average_marks() >= 75:
            return "Good"
        else:
            return "Needs Improvement"


class StudentAnalyzer:
    def __init__(self):
        self.students = []

    def load_data_from_csv(self, filename):
        with open(filename, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                student = Student(
                    row["student_id"],
                    row["name"],
                    row["python"],
                    row["sql"],
                    row["excel"],
                    row["power_bi"]
                )
                self.students.append(student)

    def show_all_students(self):
        print("\nStudent Performance Report")
        print("-" * 70)
        for student in self.students:
            print(
                f"ID: {student.student_id}, "
                f"Name: {student.name}, "
                f"Total: {student.total_marks()}, "
                f"Average: {student.average_marks():.2f}, "
                f"Grade: {student.grade()}, "
                f"Status: {student.performance_status()}"
            )

    def class_average(self):
        total_avg = sum(student.average_marks() for student in self.students)
        return total_avg / len(self.students)

    def topper(self):
        return max(self.students, key=lambda student: student.total_marks())

    def subject_average(self):
        python_avg = sum(student.python for student in self.students) / len(self.students)
        sql_avg = sum(student.sql for student in self.students) / len(self.students)
        excel_avg = sum(student.excel for student in self.students) / len(self.students)
        power_bi_avg = sum(student.power_bi for student in self.students) / len(self.students)

        return {
            "Python": python_avg,
            "SQL": sql_avg,
            "Excel": excel_avg,
            "Power BI": power_bi_avg
        }

    def failed_students(self):
        return [student for student in self.students if student.average_marks() < 60]


# Main Program
analyzer = StudentAnalyzer()
analyzer.load_data_from_csv("students.csv")
analyzer.show_all_students()

print("\nClass Average:", round(analyzer.class_average(), 2))

topper = analyzer.topper()
print(f"\nTopper: {topper.name} with total marks {topper.total_marks()}")

print("\nSubject Averages:")
for subject, avg in analyzer.subject_average().items():
    print(f"{subject}: {avg:.2f}")

print("\nStudents Needing Improvement:")
for student in analyzer.failed_students():
    print(f"{student.name} - Average: {student.average_marks():.2f}")
