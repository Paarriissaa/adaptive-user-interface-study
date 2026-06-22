import streamlit as st
import pandas as pd
import os

# PAGE CONFIG

st.set_page_config(
    page_title="HCI Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 HCI Experiment Analytics Dashboard")

# LOAD DATA

file_path = "data/results_sample.csv"

if not os.path.exists(file_path):
    st.error("No dataset found.")
    st.stop()

df = pd.read_csv(file_path)

# DATASET OVERVIEW

st.header("Dataset Overview")

total_records = len(df)

total_participants = df["user_id"].nunique()

accuracy = round(
    (
        len(df[df["error"] == 0])
        /
        len(df)
    ) * 100,
    2
)

avg_time = round(
    df["time_sec"].mean(),
    2
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Records",
        total_records
    )

with col2:
    st.metric(
        "Participants",
        total_participants
    )

with col3:
    st.metric(
        "Accuracy %",
        accuracy
    )

with col4:
    st.metric(
        "Avg Time",
        f"{avg_time} sec"
    )

# STATIC VS ADAPTIVE

st.markdown("---")
st.header("Static vs Adaptive")

if "mode" in df.columns:

    avg_time_mode = (
        df.groupby("mode")["time_sec"]
        .mean()
        .round(2)
    )

    st.subheader("Average Completion Time")

    st.bar_chart(avg_time_mode)

    st.dataframe(
        avg_time_mode.reset_index(),
        use_container_width=True
    )

    error_mode = (
        df.groupby("mode")["error"]
        .mean()
        .round(3)
    )

    st.subheader("Error Rate")

    st.bar_chart(error_mode)

    st.dataframe(
        error_mode.reset_index(),
        use_container_width=True
    )

# DIFFICULTY ANALYSIS

st.markdown("---")
st.header("Difficulty Analysis")

if "difficulty" in df.columns:

    avg_time_diff = (
        df.groupby("difficulty")["time_sec"]
        .mean()
        .round(2)
    )

    st.subheader(
        "Average Time by Difficulty"
    )

    st.bar_chart(avg_time_diff)

    st.dataframe(
        avg_time_diff.reset_index(),
        use_container_width=True
    )

    error_diff = (
        df.groupby("difficulty")["error"]
        .mean()
        .round(3)
    )

    st.subheader(
        "Error Rate by Difficulty"
    )

    st.bar_chart(error_diff)

    st.dataframe(
        error_diff.reset_index(),
        use_container_width=True
    )

# HINT ANALYSIS

st.markdown("---")
st.header("Hint Usage")

if "hint_used" in df.columns:

    hint_counts = (
        df["hint_used"]
        .value_counts()
    )

    st.bar_chart(
        hint_counts
    )

    st.dataframe(
        hint_counts.reset_index(),
        use_container_width=True
    )

# PARTICIPANT ANALYSIS

st.markdown("---")
st.header("Participant Analysis")

participants = sorted(
    df["user_id"].unique()
)

selected_user = st.selectbox(
    "Select Participant",
    participants
)

user_df = df[
    df["user_id"]
    == selected_user
]

user_accuracy = round(
    (
        len(
            user_df[
                user_df["error"] == 0
            ]
        )
        /
        len(user_df)
    ) * 100,
    2
)

user_avg_time = round(
    user_df["time_sec"].mean(),
    2
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "User Accuracy",
        f"{user_accuracy}%"
    )

with col2:
    st.metric(
        "User Avg Time",
        f"{user_avg_time} sec"
    )

st.subheader(
    "Task History"
)

st.dataframe(
    user_df,
    use_container_width=True
)

# RAW DATASET

st.markdown("---")
st.header("Raw Dataset")

st.dataframe(
    df,
    use_container_width=True
)

# DOWNLOAD DATASET

st.download_button(
    label="📥 Download Dataset",
    data=df.to_csv(index=False),
    file_name="results.csv",
    mime="text/csv"
)