import pandas as pd
import random
import os
from datetime import datetime, timedelta

os.makedirs("data", exist_ok=True)

records = []

users = [f"U{i}" for i in range(1, 11)]

current_time = datetime.now()

for user in users:

    age = random.randint(20, 30)

    for task in range(1, 11):

        mode = random.choice(
            ["Static", "Adaptive"]
        )

        difficulty = random.choice(
            ["easy", "medium", "hard"]
        )

        if difficulty == "easy":
            base_time = random.uniform(4, 8)

        elif difficulty == "medium":
            base_time = random.uniform(8, 14)

        else:
            base_time = random.uniform(14, 22)

        if mode == "Adaptive":
            base_time *= 0.85

        error_probability = {
            "easy": 0.05,
            "medium": 0.15,
            "hard": 0.30
        }[difficulty]

        if mode == "Adaptive":
            error_probability *= 0.6

        error = (
            1
            if random.random() < error_probability
            else 0
        )

        hint_used = (
            True
            if mode == "Adaptive"
            and difficulty != "easy"
            and random.random() < 0.4
            else False
        )

        records.append({

            "timestamp":
                current_time,

            "user_id":
                user,

            "age":
                age,

            "mode":
                mode,

            "difficulty":
                difficulty,

            "task_number":
                task,

            "task_name":
                random.choice([
                    "Mouse",
                    "Keyboard",
                    "Monitor",
                    "USB",
                    "SSD",
                    "Router",
                    "Printer",
                    "Camera"
                ]),

            "answer":
                random.randint(10, 1200),

            "correct_answer":
                random.randint(10, 1200),

            "error":
                error,

            "time_sec":
                round(base_time, 2),

            "hint_used":
                hint_used
        })

        current_time += timedelta(
            seconds=random.randint(20, 60)
        )

df = pd.DataFrame(records)

df.to_csv(
    "data/results.csv",
    index=False
)

print(
    f"Dataset generated: {len(df)} records"
)