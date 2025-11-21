import streamlit as st
import mysql.connector

# ---------------- DB Connection -----------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="test"
    )

# ---------------- Add Student --------------------
def add_student(name, marks):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO std (name, marks) VALUES (%s, %s)", (name, marks))
    conn.commit()
    conn.close()

# ---------------- Fetch All -----------------------
def fetch_all():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM std")
    data = cur.fetchall()
    conn.close()
    return data

# ---------------- Search by ID --------------------
def search_student(student_id):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM std WHERE id=%s", (student_id,))
    data = cur.fetchone()
    conn.close()
    return data

# ---------------- Update Marks --------------------
def update_marks(student_id, marks):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE std SET marks=%s WHERE id=%s", (marks, student_id))
    conn.commit()
    conn.close()

# ---------------- Delete Student ------------------
def delete_student(student_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM std WHERE id=%s", (student_id,))
    conn.commit()
    conn.close()

# ---------------- STREAMLIT UI --------------------
st.title("🎓 Student Database Management")

menu = ["Add Student", "View Students", "Search Student", "Update Marks", "Delete Student"]
choice = st.sidebar.selectbox("Select Action", menu)

# ----------- ADD STUDENT ------------------------
if choice == "Add Student":
    st.subheader("➕ Add Student")
    name = st.text_input("Enter Student Name")
    marks = st.number_input("Enter Marks", min_value=0)

    if st.button("Save"):
        add_student(name, marks)
        st.success(f"✔ {name} added successfully!")

# ----------- VIEW ALL STUDENTS -------------------
elif choice == "View Students":
    st.subheader("📋 All Students")
    data = fetch_all()
    st.table(data)

# ----------- SEARCH STUDENT ----------------------
elif choice == "Search Student":
    st.subheader("🔍 Search Student")
    sid = st.number_input("Enter Student ID", min_value=1)

    if st.button("Search"):
        data = search_student(sid)
        if data:
            st.write(data)
        else:
            st.error("❌ Student not found!")

# ----------- UPDATE MARKS ------------------------
elif choice == "Update Marks":
    st.subheader("✏ Update Marks")
    sid = st.number_input("Enter Student ID", min_value=1)
    marks = st.number_input("Enter New Marks", min_value=0)

    if st.button("Update"):
        update_marks(sid, marks)
        st.success("🔄 Marks updated successfully!")

# ----------- DELETE STUDENT ----------------------
elif choice == "Delete Student":
    st.subheader("🗑 Delete Student")
    sid = st.number_input("Enter Student ID", min_value=1)

    if st.button("Delete"):
        delete_student(sid)
        st.success("🗑 Student deleted successfully!")
