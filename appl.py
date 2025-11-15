import streamlit as st

st.set_page_config(page_title="To-Do List App", page_icon="📝", layout="centered")
st.title("📝 Simple To-Do List App")
st.write("Add your daily tasks and keep track of them easily!")

# -------------------------------
# Initialize Session State
# -------------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# -------------------------------
# Callback Function (Safe Input Clear)
# -------------------------------
def add_task():
    task = st.session_state.new_task
    if task.strip():
        st.session_state.tasks.append({"task": task.strip(), "done": False})
    st.session_state.new_task = ""   # SAFE – input gets cleared

# -------------------------------
# Input + Add Button
# -------------------------------
st.text_input("✍️ Enter a new task", key="new_task")
st.button("Add Task", on_click=add_task)

st.divider()

# -------------------------------
# Show Tasks
# -------------------------------
st.subheader("✅ Your Tasks")

if st.session_state.tasks:
    for i, t in enumerate(st.session_state.tasks):
        col1, col2, col3 = st.columns([0.06, 0.8, 0.14])

        done = col1.checkbox("", value=t["done"], key=f"done_{i}")
        st.session_state.tasks[i]["done"] = done

        col2.write(f"~~{t['task']}~~" if done else t["task"])

        if col3.button("Delete", key=f"del_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

else:
    st.info("No tasks added yet!")

st.divider()

# -------------------------------
# Clear Completed
# -------------------------------
if st.button("🗑️ Clear Completed"):
    st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
    st.success("Cleared completed tasks!")
