import numpy as np

# =========================
# Initialize Empty Array
# =========================
def create_student_array():
    return np.empty((0, 3), dtype=object)


# =========================
# Add Student (Array)
# =========================
def add_student(students, roll_number, name, cgpa):
    new_student = np.array([[roll_number, name, cgpa]], dtype=object)
    students = np.vstack((students, new_student))
    return students, "Student added successfully."


# =========================
# Search Student (Linear Search)
# =========================
def search_student(students, roll_number):
    for i in range(len(students)):
        if students[i][0] == roll_number:
            return i
    return -1


# =========================
# Update Student
# =========================
def update_student(students, roll_number, name, cgpa):
    index = search_student(students, roll_number)
    if index != -1:
        students[index] = [roll_number, name, cgpa]
        return students, "Student updated successfully."
    else:
        return students, "Student not found."


# =========================
# Delete Student (By Roll No)
# =========================
def delete_student(students, roll_number):
    index = search_student(students, roll_number)
    if index != -1:
        students = np.delete(students, index, axis=0)
        return students, "Student deleted successfully."
    else:
        return students, "Student not found."


# =========================
# Stack Delete (LIFO)
# =========================
def delete_stack(students):
    if len(students) > 0:
        removed = students[-1]
        students = np.delete(students, -1, axis=0)
        return students, f"Stack Delete (LIFO): {removed[1]} removed."
    else:
        return students, "No students to delete."


# =========================
# Queue Delete (FIFO)
# =========================
def delete_queue(students):
    if len(students) > 0:
        removed = students[0]
        students = np.delete(students, 0, axis=0)
        return students, f"Queue Delete (FIFO): {removed[1]} removed."
    else:
        return students, "No students to delete."


# =========================
# Sort Students by CGPA
# =========================
def sort_students_by_cgpa(students):
    if len(students) > 0:
        students = students[students[:, 2].argsort()[::-1]]
        return students, "Students sorted by CGPA (Descending)."
    else:
        return students, "No students to sort."


# =========================
# Display Students
# =========================
def get_students(students):
    return [
        {
            "Roll Number": row[0],
            "Name": row[1],
            "CGPA": row[2]
        }
        for row in students
    ]
