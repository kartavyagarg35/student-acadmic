import streamlit as st

st.set_page_config(
    page_title="Student Academic Record Management",
    page_icon="🎓",
    layout="wide"
)

if "students" not in st.session_state:
    st.session_state.students = [
        {"student_id": 101, "name": "Aarav Sharma", "department": "CSE", "semester": 3, "email": "aarav@college.edu"},
        {"student_id": 102, "name": "Diya Verma", "department": "ECE", "semester": 5, "email": "diya@college.edu"},
        {"student_id": 103, "name": "Kabir Singh", "department": "CSE", "semester": 3, "email": "kabir@college.edu"},
    ]

if "marks" not in st.session_state:
    st.session_state.marks = [
        {"mark_id": 1, "student_id": 101, "subject": "DBMS", "marks": 88},
        {"mark_id": 2, "student_id": 101, "subject": "DSA", "marks": 92},
        {"mark_id": 3, "student_id": 102, "subject": "OS", "marks": 85},
        {"mark_id": 4, "student_id": 103, "subject": "DBMS", "marks": 76},
    ]

DEPARTMENTS = ["CSE", "ECE", "ME", "CE", "IT", "AIML"]

def get_grade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    return "F"

def to_csv(data):
    if not data:
        return ""
    headers = list(data[0].keys())
    lines = [",".join(headers)]
    for row in data:
        lines.append(",".join(str(row[h]) for h in headers))
    return "\n".join(lines)

# ==================== HEADER & LIVE METRICS ====================
st.title("🎓 Student Academic Record Management")
st.caption("Interactive CRUD System — Table 1 (Student Info) & Table 2 (Student Marks)")

total_students = len(st.session_state.students)
total_marks = len(st.session_state.marks)
avg_score = round(sum(m["marks"] for m in st.session_state.marks) / total_marks, 1) if total_marks else 0
highest_score = max((m["marks"] for m in st.session_state.marks), default=0)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Students", total_students)
m2.metric("Marks Entries", total_marks)
m3.metric("Class Average", f"{avg_score}%")
m4.metric("Highest Score", f"{highest_score}/100")

st.divider()

# ==================== SIDEBAR NAVIGATION ====================
menu = st.sidebar.radio(
    "Navigation",
    ["📊 Dashboard & Report Card", "👤 Table 1: Student Info", "📝 Table 2: Student Marks"]
)

st.sidebar.divider()
st.sidebar.info("Tip: All changes update live across tables, charts, and metrics.")

# ==================== DASHBOARD & REPORT CARD ====================
if menu == "📊 Dashboard & Report Card":
    st.header("Student Report Card & Analytics")

    if st.session_state.students:
        student_map = {f"{s['student_id']} - {s['name']}": s for s in st.session_state.students}
        selected_label = st.selectbox("Select a Student to View Report Card", list(student_map.keys()))
        student = student_map[selected_label]

        student_marks = [m for m in st.session_state.marks if m["student_id"] == student["student_id"]]

        col1, col2 = st.columns([1, 2])
        with col1:
            st.subheader("Profile")
            st.write(f"**ID:** {student['student_id']}")
            st.write(f"**Name:** {student['name']}")
            st.write(f"**Department:** {student['department']}")
            st.write(f"**Semester:** {student['semester']}")
            st.write(f"**Email:** {student['email']}")

            if student_marks:
                avg = round(sum(m["marks"] for m in student_marks) / len(student_marks), 1)
                st.metric("Student Average", f"{avg}%", f"Grade: {get_grade(avg)}")
            else:
                st.warning("No marks recorded for this student yet.")

        with col2:
            st.subheader("Subject Performance")
            if student_marks:
                chart_data = {m["subject"]: m["marks"] for m in student_marks}
                st.bar_chart(chart_data)
                display_marks = [
                    {**m, "grade": get_grade(m["marks"])} for m in student_marks
                ]
                st.dataframe(display_marks, use_container_width=True, hide_index=True)
            else:
                st.info("Add marks in Table 2 to see the performance chart.")
    else:
        st.info("Add students in Table 1 to view report cards.")

# ==================== TABLE 1: STUDENT INFO (5 ATTRIBUTES) ====================
elif menu == "👤 Table 1: Student Info":
    st.header("Table 1: Student Information")
    tab1, tab2, tab3, tab4 = st.tabs(["🔍 Read & Search", "➕ Create", "✏️ Update", "🗑️ Delete"])

    with tab1:
        f1, f2, f3 = st.columns([2, 1, 1])
        search_query = f1.text_input("Search by Name or ID", placeholder="e.g. Aarav or 101")
        dept_filter = f2.selectbox("Filter Department", ["All"] + DEPARTMENTS)
        sem_filter = f3.selectbox("Filter Semester", ["All"] + list(range(1, 9)))

        filtered = st.session_state.students
        if search_query:
            q = search_query.lower()
            filtered = [s for s in filtered if q in s["name"].lower() or q in str(s["student_id"])]
        if dept_filter != "All":
            filtered = [s for s in filtered if s["department"] == dept_filter]
        if sem_filter != "All":
            filtered = [s for s in filtered if s["semester"] == sem_filter]

        if filtered:
            st.dataframe(filtered, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Download Students CSV",
                data=to_csv(filtered),
                file_name="students.csv",
                mime="text/csv"
            )
        else:
            st.info("No matching student records found.")

    with tab2:
        st.subheader("Add New Student")
        with st.form("add_student_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            student_id = c1.number_input("Student ID", min_value=1, step=1)
            name = c2.text_input("Full Name")
            department = c1.selectbox("Department", DEPARTMENTS)
            semester = c2.slider("Semester", min_value=1, max_value=8, value=1)
            email = st.text_input("Email", placeholder="student@college.edu")
            submit = st.form_submit_button("Add Student", type="primary")

            if submit:
                ids = [s["student_id"] for s in st.session_state.students]
                if not name.strip() or not email.strip():
                    st.error("Please fill all fields.")
                elif student_id in ids:
                    st.error("Student ID already exists.")
                else:
                    st.session_state.students.append({
                        "student_id": int(student_id),
                        "name": name.strip(),
                        "department": department,
                        "semester": int(semester),
                        "email": email.strip()
                    })
                    st.toast(f"Added {name}!", icon="✅")
                    st.rerun()

    with tab3:
        st.subheader("Update Student")
        if st.session_state.students:
            ids = [s["student_id"] for s in st.session_state.students]
            selected_id = st.selectbox("Select Student ID to Update", ids)
            current = next(s for s in st.session_state.students if s["student_id"] == selected_id)

            with st.form("update_student_form"):
                c1, c2 = st.columns(2)
                name = c1.text_input("Full Name", value=current["name"])
                dept_index = DEPARTMENTS.index(current["department"]) if current["department"] in DEPARTMENTS else 0
                department = c2.selectbox("Department", DEPARTMENTS, index=dept_index)
                semester = c1.slider("Semester", min_value=1, max_value=8, value=current["semester"])
                email = c2.text_input("Email", value=current["email"])
                update = st.form_submit_button("Save Changes", type="primary")

                if update:
                    current["name"] = name.strip()
                    current["department"] = department
                    current["semester"] = int(semester)
                    current["email"] = email.strip()
                    st.toast(f"Updated Student {selected_id}!", icon="✏️")
                    st.rerun()
        else:
            st.info("No students available to update.")

    with tab4:
        st.subheader("Delete Student")
        if st.session_state.students:
            student_options = {f"{s['student_id']} - {s['name']}": s["student_id"] for s in st.session_state.students}
            selected_del = st.selectbox("Select Student to Delete", list(student_options.keys()))
            delete_id = student_options[selected_del]
            confirm = st.checkbox(f"I confirm deleting Student {selected_del} and all their marks.")

            if st.button("Delete Student", type="primary", disabled=not confirm):
                st.session_state.students = [s for s in st.session_state.students if s["student_id"] != delete_id]
                st.session_state.marks = [m for m in st.session_state.marks if m["student_id"] != delete_id]
                st.toast(f"Deleted Student {delete_id}", icon="🗑️")
                st.rerun()
        else:
            st.info("No students available to delete.")

# ==================== TABLE 2: STUDENT MARKS ====================
elif menu == "📝 Table 2: Student Marks":
    st.header("Table 2: Student Marks")
    tab1, tab2, tab3, tab4 = st.tabs(["🔍 Read & Filter", "➕ Create", "✏️ Update", "🗑️ Delete"])

    with tab1:
        f1, f2 = st.columns(2)
        student_ids = ["All"] + [s["student_id"] for s in st.session_state.students]
        sel_stu = f1.selectbox("Filter by Student ID", student_ids)
        sub_query = f2.text_input("Search Subject", placeholder="e.g. DBMS, DSA")

        filtered_marks = st.session_state.marks
        if sel_stu != "All":
            filtered_marks = [m for m in filtered_marks if m["student_id"] == sel_stu]
        if sub_query:
            filtered_marks = [m for m in filtered_marks if sub_query.lower() in m["subject"].lower()]

        if filtered_marks:
            name_lookup = {s["student_id"]: s["name"] for s in st.session_state.students}
            enriched = [
                {
                    "mark_id": m["mark_id"],
                    "student_id": m["student_id"],
                    "student_name": name_lookup.get(m["student_id"], "Unknown"),
                    "subject": m["subject"],
                    "marks": m["marks"],
                    "grade": get_grade(m["marks"])
                }
                for m in filtered_marks
            ]
            st.dataframe(enriched, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Download Marks CSV",
                data=to_csv(enriched),
                file_name="marks.csv",
                mime="text/csv"
            )
        else:
            st.info("No matching marks records found.")

    with tab2:
        st.subheader("Add Marks")
        if st.session_state.students:
            student_options = {f"{s['student_id']} - {s['name']}": s["student_id"] for s in st.session_state.students}
            with st.form("add_marks_form", clear_on_submit=True):
                c1, c2 = st.columns(2)
                mark_id = c1.number_input("Mark ID", min_value=1, step=1)
                selected_stu = c2.selectbox("Student", list(student_options.keys()))
                subject = c1.text_input("Subject", placeholder="e.g. DBMS")
                marks = c2.slider("Marks", min_value=0, max_value=100, value=75)
                submit = st.form_submit_button("Add Marks", type="primary")

                if submit:
                    mark_ids = [m["mark_id"] for m in st.session_state.marks]
                    if not subject.strip():
                        st.error("Please enter a subject.")
                    elif mark_id in mark_ids:
                        st.error("Mark ID already exists.")
                    else:
                        st.session_state.marks.append({
                            "mark_id": int(mark_id),
                            "student_id": int(student_options[selected_stu]),
                            "subject": subject.strip(),
                            "marks": int(marks)
                        })
                        st.toast("Marks added!", icon="✅")
                        st.rerun()
        else:
            st.warning("Add a student in Table 1 first.")

    with tab3:
        st.subheader("Update Marks")
        if st.session_state.marks:
            mark_ids = [m["mark_id"] for m in st.session_state.marks]
            selected_mark_id = st.selectbox("Select Mark ID to Update", mark_ids)
            current = next(m for m in st.session_state.marks if m["mark_id"] == selected_mark_id)

            with st.form("update_marks_form"):
                c1, c2 = st.columns(2)
                subject = c1.text_input("Subject", value=current["subject"])
                marks = c2.slider("Marks", min_value=0, max_value=100, value=current["marks"])
                update = st.form_submit_button("Update Marks", type="primary")

                if update:
                    current["subject"] = subject.strip()
                    current["marks"] = int(marks)
                    st.toast(f"Updated Mark ID {selected_mark_id}!", icon="✏️")
                    st.rerun()
        else:
            st.info("No marks available to update.")

    with tab4:
        st.subheader("Delete Marks")
        if st.session_state.marks:
            mark_options = {
                f"ID {m['mark_id']} | Student {m['student_id']} - {m['subject']} ({m['marks']})": m["mark_id"]
                for m in st.session_state.marks
            }
            selected_del = st.selectbox("Select Mark Record to Delete", list(mark_options.keys()))
            delete_mark_id = mark_options[selected_del]
            confirm = st.checkbox(f"I confirm deleting {selected_del}.")

            if st.button("Delete Marks", type="primary", disabled=not confirm):
                st.session_state.marks = [m for m in st.session_state.marks if m["mark_id"] != delete_mark_id]
                st.toast(f"Deleted Mark ID {delete_mark_id}", icon="🗑️")
                st.rerun()
        else:
            st.info("No marks available to delete.")