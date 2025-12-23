import streamlit as st
import numpy as np
from student_management import *

st.title("🎓 Student Record Management System (Using NumPy Array)")

# Initialize array in session
if "students" not in st.session_state:
    st.session_state.students = create_student_array()

menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Add Student",
        "Update Student",
        "Delete Student (By Roll No)",
        "Search Student",
        "Sort Students",
        "Display Students",
        "Delete using Stack (LIFO)",
        "Delete using Queue (FIFO)"
    ]
)

# =========================
# Add Student
# =========================
if menu == "Add Student":
    st.subheader("Add Student")
    roll = st.number_input("Roll Number", step=1)
    name = st.text_input("Name")
    cgpa = st.number_input("CGPA", min_value=0.0, max_value=4.0)

    if st.button("Add"):
        st.session_state.students, msg = add_student(
            st.session_state.students, roll, name, cgpa
        )
        st.success(msg)


# =========================
# Update Student
# =========================
elif menu == "Update Student":
    st.subheader("Update Student")
    roll = st.number_input("Roll Number to Update", step=1)
    name = st.text_input("New Name")
    cgpa = st.number_input("New CGPA", min_value=0.0, max_value=4.0)

    if st.button("Update"):
        st.session_state.students, msg = update_student(
            st.session_state.students, roll, name, cgpa
        )
        st.info(msg)


# =========================
# Delete Student (Roll No)
# =========================
elif menu == "Delete Student (By Roll No)":
    st.subheader("Delete Student")
    roll = st.number_input("Roll Number to Delete", step=1)

    if st.button("Delete"):
        st.session_state.students, msg = delete_student(
            st.session_state.students, roll
        )
        st.warning(msg)


# =========================
# Search Student
# =========================
elif menu == "Search Student":
    st.subheader("Search Student")
    roll = st.number_input("Roll Number to Search", step=1)

    if st.button("Search"):
        index = search_student(st.session_state.students, roll)
        if index != -1:
            s = st.session_state.students[index]
            st.success(f"Found: {s[1]}, CGPA: {s[2]}")
        else:
            st.error("Student not found")


# =========================
# Sort Students
# =========================
elif menu == "Sort Students":
    if st.button("Sort by CGPA"):
        st.session_state.students, msg = sort_students_by_cgpa(
            st.session_state.students
        )
        st.success(msg)


# =========================
# Display Students
# =========================
elif menu == "Display Students":
    st.subheader("Student Records")
    data = get_students(st.session_state.students)
    if data:
        st.table(data)
    else:
        st.info("No students available")


# =========================
# Stack Delete
# =========================
elif menu == "Delete using Stack (LIFO)":
    if st.button("Delete Last Student"):
        st.session_state.students, msg = delete_stack(
            st.session_state.students
        )
        st.warning(msg)


# =========================
# Queue Delete
# =========================
elif menu == "Delete using Queue (FIFO)":
    if st.button("Delete First Student"):
        st.session_state.students, msg = delete_queue(
            st.session_state.students
        )
        st.warning(msg)
