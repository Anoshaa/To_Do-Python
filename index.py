import streamlit as st
import json
import os

# File to store tasks
TASKS_FILE = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f)

# Initialize tasks
if 'tasks' not in st.session_state:
    st.session_state.tasks = load_tasks()

# Functions
def add_task():
    task = st.session_state.new_task.strip()
    if task != "":
        st.session_state.tasks.append({"task": task, "done": False})
        st.session_state.new_task = ""
        save_tasks(st.session_state.tasks)

def toggle_task(index):
    st.session_state.tasks[index]["done"] = not st.session_state.tasks[index]["done"]
    save_tasks(st.session_state.tasks)

def delete_task(index):
    st.session_state.tasks.pop(index)
    save_tasks(st.session_state.tasks)

# Streamlit UI
st.set_page_config(page_title="📝 To-Do App", page_icon="✅", layout="centered")
st.title("📝 To-Do App")

st.text_input("Add a new task:", key="new_task", on_change=add_task)

if st.session_state.tasks:
    for i, task_item in enumerate(st.session_state.tasks):
        cols = st.columns([0.1, 0.7, 0.2])
        with cols[0]:
            st.checkbox("", value=task_item["done"], key=f"check_{i}", on_change=toggle_task, args=(i,))
        with cols[1]:
            if task_item["done"]:
                st.markdown(f"~~{task_item['task']}~~")
            else:
                st.markdown(task_item["task"])
        with cols[2]:
            st.button("🗑️", key=f"delete_{i}", on_click=delete_task, args=(i,))
else:
    st.info("No tasks yet. Add a task to get started!")