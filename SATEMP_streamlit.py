import streamlit as st

# --- USER DATABASE (for demo only) ---
users = {
    "teacher1": {"password": "admin123", "role": "teacher"},
    "student1": {"password": "stud123", "role": "student", "year": "3"},
    "student2": {"password": "stud456", "role": "student", "year": "2"},
}

# --- SESSION STATE ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# --- LOGIN PAGE ---
def login_page():
    st.title("🔑 College Task Manager Login")
    st.markdown("*Demo Users:* teacher1/admin123, student1/stud123 (Year 3), student2/stud456 (Year 2)")
    
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users and users[username]["password"] == password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("❌ Invalid username or password")

# --- MAIN APP ---
def main_app():
    user = users[st.session_state.username]
    st.sidebar.success(f"Logged in as: *{st.session_state.username} ({user['role']})*")
    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.rerun()

    st.title("📚 College Task Manager")
    st.subheader(f"Welcome {st.session_state.username}! 🎓")

    # Sidebar menu
    menu = ["Show All Tasks"]
    if user["role"] == "teacher":
        menu += ["Add New Task", "Remove Task"]

    choice = st.sidebar.radio("Choose an action:", menu)

    # Show tasks
    if choice == "Show All Tasks":
        tasks_to_show = st.session_state.tasks
        if user["role"] == "student":
            tasks_to_show = [t for t in tasks_to_show if t["year"] == user["year"]]
        
        if not tasks_to_show:
            st.info("🎓 No tasks found. You're all caught up!")
        else:
            st.subheader("📋 Your College Tasks")
            for i, task in enumerate(tasks_to_show, 1):
                st.write(f"{i}. [{task['type']}] *{task['description']}* (Due: {task['due_date']})")

    # Add new task (Teacher only)
    elif choice == "Add New Task":
        st.subheader("➕ Add New Task")
        task_type = st.selectbox("Select task type:", ["Assignment", "Exam", "Event", "Personal"])
        description = st.text_input("Task description")
        due_date = st.text_input("Due date (e.g., 15-Sep)")
        year = st.selectbox("Select year:", ["1", "2", "3", "4"])
        if st.button("Add Task"):
            st.session_state.tasks.append({
                "type": task_type,
                "description": description,
                "due_date": due_date,
                "year": year
            })
            st.success("✅ Task added successfully!")

    # Remove task (Teacher only)
    elif choice == "Remove Task":
        st.subheader("🗑 Remove Task")
        if not st.session_state.tasks:
            st.info("🎓 No tasks to remove.")
        else:
            task_options = [f"[{t['type']}] {t['description']} (Due: {t['due_date']}, Year: {t['year']})"
                            for t in st.session_state.tasks]
            selected_task = st.selectbox("Select a task to remove:", task_options)
            if st.button("Remove"):
                index = task_options.index(selected_task)
                removed = st.session_state.tasks.pop(index)
                st.success(f"❌ Removed task: [{removed['type']}] {removed['description']}")

    st.markdown("---")
    st.caption("👩‍💻 Built with Streamlit | Role-based Access | Logout Enabled ✅")

# --- APP ENTRY POINT ---
if st.session_state.logged_in:
    main_app()
else:
    login_page()
