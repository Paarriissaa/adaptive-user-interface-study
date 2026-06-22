import streamlit as st
import pandas as pd
import os
import time
import random
from datetime import datetime

st.set_page_config(
    page_title="Adaptive Interface Study",
    page_icon="🧠",
    layout="centered"
)

os.makedirs("data", exist_ok=True)

TOTAL_TASKS = 10

easy_items = {
    "Mouse": 20, "Keyboard": 50, "Monitor": 200, "USB": 10, "SSD": 120
}
medium_items = {
    "Mouse": 20, "Keyboard": 50, "Monitor": 200, "USB": 10, "SSD": 120,
    "Printer": 300, "Router": 150, "Speaker": 80, "Webcam": 60, "HDD": 100
}
hard_items = {
    "Mouse": 20, "Keyboard": 50, "Monitor": 200, "USB": 10, "SSD": 120,
    "Printer": 300, "Router": 150, "Speaker": 80, "Webcam": 60, "HDD": 100,
    "RAM": 70, "GPU": 500, "Microphone": 90, "Scanner": 200, "Projector": 600,
    "Laptop": 1200, "Tablet": 800, "Dock": 110, "Switch": 140, "Camera": 250
}
products_map = {"easy": easy_items, "medium": medium_items, "hard": hard_items}

# session state

if "phase"           not in st.session_state: st.session_state.phase           = "setup"
if "difficulty"      not in st.session_state: st.session_state.difficulty      = None
if "mode"            not in st.session_state: st.session_state.mode            = None
if "user_id"         not in st.session_state: st.session_state.user_id         = ""
if "age"             not in st.session_state: st.session_state.age             = 20
if "start_time"      not in st.session_state: st.session_state.start_time      = None
if "hint_shown"      not in st.session_state: st.session_state.hint_shown      = False
if "submitted"       not in st.session_state: st.session_state.submitted       = False
if "task_count"      not in st.session_state: st.session_state.task_count      = 1
if "session_correct" not in st.session_state: st.session_state.session_correct = 0
if "session_total"   not in st.session_state: st.session_state.session_total   = 0
if "session_times"   not in st.session_state: st.session_state.session_times   = []
if "last_error"      not in st.session_state: st.session_state.last_error      = 0
if "current_task"    not in st.session_state: st.session_state.current_task    = None

#SETUP

if st.session_state.phase == "setup":

    st.title("🧠 Adaptive Interface Study")
    st.write("HCI Experiment: Static vs Adaptive Interface")
    st.markdown("---")

    st.subheader("Participant Information")
    user_id = st.text_input("User ID", value=st.session_state.user_id)
    age = st.number_input("Age", min_value=18, max_value=60, value=st.session_state.age)

    st.markdown("---")
    st.subheader("Experiment Settings")

    difficulty = st.radio(
        "Select Difficulty",
        ["easy", "medium", "hard"],
        format_func=lambda x: x.capitalize(),
        horizontal=True
    )
    mode = st.radio("Select Mode", ["Static", "Adaptive"], horizontal=True)

    st.markdown("---")

    if st.button("🚀 Start Experiment", use_container_width=True):
        if user_id.strip() == "":
            st.error("Please enter your User ID.")
        else:
            st.session_state.user_id    = user_id.strip()
            st.session_state.age        = age
            st.session_state.difficulty = difficulty
            st.session_state.mode       = mode
            st.session_state.phase      = "experiment"
            st.session_state.current_task = random.choice(list(products_map[difficulty].keys()))
            st.session_state.start_time   = time.time()
            st.rerun()

# EXPERIMENT

elif st.session_state.phase == "experiment":

    products  = products_map[st.session_state.difficulty]
    task_item = st.session_state.current_task
    mode      = st.session_state.mode

    st.title("Adaptive Interface + Behavior Study")
    st.write("HCI Experiment: Static vs Adaptive Interface")
    st.write(f"**Participant:** {st.session_state.user_id} | **Mode:** {mode} | **Difficulty:** {st.session_state.difficulty.upper()}")

    completed = max(st.session_state.task_count - 1, 0)
    st.progress(min(completed / TOTAL_TASKS, 1.0))
    st.write(f"### Task {st.session_state.task_count} of {TOTAL_TASKS}")

    st.subheader("Task")
    st.write(f"Find the price of **{task_item}** from the table below.")

    df_table = pd.DataFrame(list(products.items()), columns=["Item", "Price"])
    st.table(df_table)

    answer = st.number_input(
        "Your Answer", min_value=0, step=1,
        key=f"answer_{st.session_state.task_count}"
    )

    # Adaptive Hint
    if mode == "Adaptive" and st.session_state.last_error == 1:
        item_list    = list(products.keys())
        target_index = item_list.index(task_item)
        if target_index < len(item_list) / 2:
            st.warning("Hint: The target item is located in the UPPER half of the table.")
        else:
            st.warning("Hint: The target item is located in the LOWER half of the table.")
        st.session_state.hint_shown = True
    else:
        st.session_state.hint_shown = False

    if st.button("Submit Answer"):
        if st.session_state.user_id.strip() == "":
            st.error("Please enter User ID")
        else:
            duration       = round(time.time() - st.session_state.start_time, 2)
            correct_answer = products[task_item]
            error          = 0 if answer == correct_answer else 1
            st.session_state.last_error = error

            new_row = pd.DataFrame({
                "timestamp":      [datetime.now()],
                "user_id":        [st.session_state.user_id],
                "age":            [st.session_state.age],
                "mode":           [mode],
                "difficulty":     [st.session_state.difficulty],
                "task_number":    [st.session_state.task_count],
                "task_name":      [task_item],
                "answer":         [answer],
                "correct_answer": [correct_answer],
                "error":          [error],
                "time_sec":       [duration],
                "hint_used":      [st.session_state.hint_shown]
            })

            file_path = "data/results.csv"
            if os.path.exists(file_path):
                new_row = pd.concat([pd.read_csv(file_path), new_row], ignore_index=True)
            new_row.to_csv(file_path, index=False)

            st.session_state.submitted      = True
            st.session_state.session_total += 1
            if error == 0:
                st.session_state.session_correct += 1
            st.session_state.session_times.append(duration)

            if error == 0:
                st.success("✅ Correct Answer!")
            else:
                st.error("❌ Incorrect Answer")
            st.write(f"Correct Answer: {correct_answer}")
            st.write(f"Your Answer: {answer}")
            st.write(f"Completion Time: {duration} sec")

    if st.session_state.submitted:
        st.markdown("---")
        if st.button("Next Task"):
            st.session_state.task_count += 1

            if st.session_state.task_count > TOTAL_TASKS:
                st.session_state.phase = "done"
                st.rerun()

            st.session_state.current_task = random.choice(list(products.keys()))
            st.session_state.start_time   = time.time()
            st.session_state.hint_shown   = False
            st.session_state.submitted    = False
            st.rerun()

    st.markdown("---")
    st.subheader("Current Session Statistics")
    if st.session_state.session_total > 0:
        accuracy = round(st.session_state.session_correct / st.session_state.session_total * 100, 2)
        avg_time = round(sum(st.session_state.session_times) / len(st.session_state.session_times), 2)
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Completed Tasks", st.session_state.session_total)
            st.metric("Correct Answers", st.session_state.session_correct)
        with col2:
            st.metric("Accuracy %", accuracy)
            st.metric("Avg Time (sec)", avg_time)

    if os.path.exists("data/results.csv"):
        with open("data/results.csv", "rb") as file:
            st.download_button(
                label="📥 Download Results CSV",
                data=file,
                file_name="results.csv",
                mime="text/csv"
            )

#DONE
elif st.session_state.phase == "done":

    accuracy = round(st.session_state.session_correct / st.session_state.session_total * 100, 2)
    avg_time = round(sum(st.session_state.session_times) / len(st.session_state.session_times), 2)

    st.balloons()
    st.success("🎉 Experiment Completed!")
    st.markdown("## Final Summary")
    st.write(f"Tasks Completed: {st.session_state.session_total}")
    st.write(f"Correct Answers: {st.session_state.session_correct}")
    st.write(f"Accuracy: {accuracy}%")
    st.write(f"Average Time: {avg_time} sec")

    if os.path.exists("data/results.csv"):
        with open("data/results.csv", "rb") as file:
            st.download_button(
                label="📥 Download Results CSV",
                data=file,
                file_name="results.csv",
                mime="text/csv"
            )