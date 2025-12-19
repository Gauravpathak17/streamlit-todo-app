import streamlit as st

st.set_page_config(page_title="To-Do App", page_icon="✅")

st.title("✅ Simple To-Do App")
st.write("Add tasks and manage your daily work.")

# Create task list in session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Input box
task = st.text_input("Enter a new task")

# Add button
if st.button("Add Task"):
    if task:
        st.session_state.tasks.append(task)
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task.")

# Display tasks
st.write("### 📋 Your Tasks")
if st.session_state.tasks:
    for i, t in enumerate(st.session_state.tasks, start=1):
        st.write(f"{i}. {t}")
else:
    st.info("No tasks added yet.")
