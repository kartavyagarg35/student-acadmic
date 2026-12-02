import streamlit as st

st.set_page_config(page_title="Student Academic Record Management", layout="wide")

if "students" not in st.session_state:
    st.session_state.students = [
        {"student_id": 101, "name": "Aarav Sharma", "department": "CSE", "semester": 3, "email": "aarav@college.edu"},
        {"student_id": 102, "name": "Diya Verma", "department": "ECE", "semester": 5, "email": "diya@college.edu"},
    ]

if "marks" not in st.session_state:
    st.session_state.marks = [
        {"mark_id": 1, "student_id": 101, "subject": "DBMS", "marks": 88},
        {"mark_id": 2, "student_id": 101, "subject": "DSA", "marks": 92},
        {"mark_id": 3, "student_id": 102, "subject": "OS", "marks": 85},
    ]

st.title("Student Academic Record Management")

menu = st.sidebar.radio(
    "Select Table",
    ["Table 1: Student Info", "Table 2: Student Marks"]
)

# ==================== TABLE 1: STUDENT INFO (5 ATTRIBUTES) ====================
if menu == "Table 1: Student Info":
    st.header("Student Information")
    tab1, tab2, tab3, tab4 = st.tabs(["Read", "Create", "Update", "Delete"])

    with tab1:
        st.subheader("All Students")
        if st.session_state.students:
            st.dataframe(st.session_state.students, use_container_width=True)
        else:
            st.info("No student records found.")

    with tab2:
        st.subheader("Add New Student")
        with st.form("add_student_form", clear_on_submit=True):
            student_id = st.number_input("Student ID", min_value=1, step=1)
            name = st.text_input("Name")
            department = st.text_input("Department")
            semester = st.number_input("Semester", min_value=1, max_value=8, step=1)
            email = st.text_input("Email")
            submit = st.form_submit_button("Add Student")

            if submit:
                ids = [s["student_id"] for s in st.session_state.students]
                if not name or not department or not email:
                    st.error("Please fill all fields.")
                elif student_id in ids:
                    st.error("Student ID already exists.")
                else:
                    st.session_state.students.append({
                        "student_id": int(student_id),
                        "name": name,
                        "department": department,
                        "semester": int(semester),
                        "email": email
                    })
                    st.success("Student added successfully.")

    with tab3:
        st.subheader("Update Student")
        if st.session_state.students:
            ids = [s["student_id"] for s in st.session_state.students]
            selected_id = st.selectbox("Select Student ID to Update", ids)
            current = next(s for s in st.session_state.students if s["student_id"] == selected_id)

            with st.form("update_student_form"):
                name = st.text_input("Name", value=current["name"])
                department = st.text_input("Department", value=current["department"])
                semester = st.number_input("Semester", min_value=1, max_value=8, step=1, value=current["semester"])
                email = st.text_input("Email", value=current["email"])
                update = st.form_submit_button("Update Student")

                if update:
                    current["name"] = name
                    current["department"] = department
                    current["semester"] = int(semester)
                    current["email"] = email
                    st.success("Student updated successfully.")
        else:
            st.info("No students available to update.")

    with tab4:
        st.subheader("Delete Student")
        if st.session_state.students:
            ids = [s["student_id"] for s in st.session_state.students]
            delete_id = st.selectbox("Select Student ID to Delete", ids)
            if st.button("Delete Student"):
                st.session_state.students = [s for s in st.session_state.students if s["student_id"] != delete_id]
                st.session_state.marks = [m for m in st.session_state.marks if m["student_id"] != delete_id]
                st.success(f"Student {delete_id} and their marks deleted.")
                st.rerun()
        else:
            st.info("No students available to delete.")

# ==================== TABLE 2: STUDENT MARKS ====================
elif menu == "Table 2: Student Marks":
    st.header("Student Marks")
    tab1, tab2, tab3, tab4 = st.tabs(["Read", "Create", "Update", "Delete"])

    with tab1:
        st.subheader("All Marks")
        if st.session_state.marks:
            st.dataframe(st.session_state.marks, use_container_width=True)
        else:
            st.info("No marks records found.")

    with tab2:
        st.subheader("Add Marks")
        if st.session_state.students:
            ids = [s["student_id"] for s in st.session_state.students]
            with st.form("add_marks_form", clear_on_submit=True):
                mark_id = st.number_input("Mark ID", min_value=1, step=1)
                student_id = st.selectbox("Student ID", ids)
                subject = st.text_input("Subject")
                marks = st.number_input("Marks", min_value=0, max_value=100, step=1)
                submit = st.form_submit_button("Add Marks")

                if submit:
                    mark_ids = [m["mark_id"] for m in st.session_state.marks]
                    if not subject:
                        st.error("Please enter a subject.")
                    elif mark_id in mark_ids:
                        st.error("Mark ID already exists.")
                    else:
                        st.session_state.marks.append({
                            "mark_id": int(mark_id),
                            "student_id": int(student_id),
                            "subject": subject,
                            "marks": int(marks)
                        })
                        st.success("Marks added successfully.")
        else:
            st.warning("Add a student in Table 1 first.")

    with tab3:
        st.subheader("Update Marks")
        if st.session_state.marks:
            mark_ids = [m["mark_id"] for m in st.session_state.marks]
            selected_mark_id = st.selectbox("Select Mark ID to Update", mark_ids)
            current = next(m for m in st.session_state.marks if m["mark_id"] == selected_mark_id)

            with st.form("update_marks_form"):
                subject = st.text_input("Subject", value=current["subject"])
                marks = st.number_input("Marks", min_value=0, max_value=100, step=1, value=current["marks"])
                update = st.form_submit_button("Update Marks")

                if update:
                    current["subject"] = subject
                    current["marks"] = int(marks)
                    st.success("Marks updated successfully.")
        else:
            st.info("No marks available to update.")

    with tab4:
        st.subheader("Delete Marks")
        if st.session_state.marks:
            mark_ids = [m["mark_id"] for m in st.session_state.marks]
            delete_mark_id = st.selectbox("Select Mark ID to Delete", mark_ids)
            if st.button("Delete Marks"):
                st.session_state.marks = [m for m in st.session_state.marks if m["mark_id"] != delete_mark_id]
                st.success(f"Mark record {delete_mark_id} deleted.")
                st.rerun()
        else:
            st.info("No marks available to delete.")