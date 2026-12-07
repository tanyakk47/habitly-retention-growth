
import pandas as pd
import numpy as np
import zipfile
import os

# =====================================================
# 1. CONFIGURATION
# =====================================================

SEED = 42
rng = np.random.default_rng(SEED)

N_USERS = 10_000

START_DATE = pd.Timestamp("2026-01-01")
END_SIGNUP = pd.Timestamp("2026-03-31")
END_OBSERVATION = pd.Timestamp("2026-07-29")

BASE_D1 = 0.35
BASE_D7 = 0.20
BASE_D30 = 0.10

# Expected treatment effect on D7
D7_UPLIFT = 0.025

OUTPUT_DIR = "habitly_dataset"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# =====================================================
# 2. USERS TABLE
# =====================================================

signup_days = (END_SIGNUP - START_DATE).days + 1

signup_dates = (
    START_DATE +
    pd.to_timedelta(
        rng.integers(0, signup_days, N_USERS),
        unit="D"
    )
)

users = pd.DataFrame({
    "user_id": [f"U{i:05d}" for i in range(1, N_USERS + 1)],
    "signup_date": signup_dates,
    "platform": rng.choice(
        ["iOS", "Android"], N_USERS, p=[0.48, 0.52]
    ),
    "acquisition_channel": rng.choice(
        ["Organic", "Paid Ads", "Referral", "Social"],
        N_USERS,
        p=[0.40, 0.30, 0.18, 0.12]
    ),
    "country": rng.choice(
        ["USA", "UK", "Canada", "Germany", "Ukraine", "Other"],
        N_USERS,
        p=[0.28, 0.18, 0.12, 0.12, 0.10, 0.20]
    ),
    "push_enabled": rng.random(N_USERS) < 0.78,
    "is_premium": rng.random(N_USERS) < 0.12
})

users["premium_date"] = pd.NaT

premium_mask = users["is_premium"]

users.loc[premium_mask, "premium_date"] = (
    users.loc[premium_mask, "signup_date"] +
    pd.to_timedelta(
        rng.integers(
            1, 61, premium_mask.sum()
        ),
        unit="D"
    )
)


# =====================================================
# 3. EXPERIMENT ASSIGNMENTS TABLE
# =====================================================

groups = np.array(
    ["Control"] * (N_USERS // 2) +
    ["Personalized"] * (N_USERS - N_USERS // 2)
)

rng.shuffle(groups)

assignments = pd.DataFrame({
    "assignment_id": [
        f"A{i:05d}" for i in range(1, N_USERS + 1)
    ],
    "user_id": users["user_id"],
    "experiment_name": "Personalized Daily Reminders",
    "experiment_group": groups,
    "assigned_at": users["signup_date"]
})


# =====================================================
# 4. HABITS TABLE
# =====================================================

categories = [
    "Fitness", "Reading", "Health",
    "Learning", "Mindfulness", "Productivity"
]

frequencies = [
    "Daily", "Weekdays", "3 times per week"
]

habit_rows = []
habits_by_user = {}

habit_counter = 1

for _, user in users.iterrows():

    n_habits = rng.choice(
        [0, 1, 2, 3, 4],
        p=[0.08, 0.34, 0.32, 0.19, 0.07]
    )

    user_habits = []

    for _ in range(n_habits):

        habit_id = f"H{habit_counter:06d}"
        habit_counter += 1

        created_at = (
            user["signup_date"] +
            pd.Timedelta(hours=int(rng.integers(0, 72)))
        )

        scheduled_hour = int(
            rng.choice([6, 7, 8, 9, 12, 17, 18, 19, 20, 21])
        )

        scheduled_time = (
            f"{scheduled_hour:02d}:00:00"
        )

        category = rng.choice(categories)
        frequency = rng.choice(frequencies)

        habit_rows.append({
            "habit_id": habit_id,
            "user_id": user["user_id"],
            "created_at": created_at,
            "category": category,
            "scheduled_time": scheduled_time,
            "frequency": frequency
        })

        user_habits.append({
            "habit_id": habit_id,
            "scheduled_hour": scheduled_hour
        })

    habits_by_user[user["user_id"]] = user_habits

habits = pd.DataFrame(habit_rows)


# =====================================================
# 5. EVENTS TABLE
# =====================================================

event_rows = []
event_counter = 1

def add_event(user_id, event_time, event_type, habit_id=None):
    global event_counter

    event_rows.append({
        "event_id": f"E{event_counter:08d}",
        "user_id": user_id,
        "event_time": event_time,
        "event_type": event_type,
        "habit_id": habit_id
    })

    event_counter += 1


def retention_probability(day):

    anchors = [
        (1, BASE_D1),
        (7, BASE_D7),
        (30, BASE_D30),
        (120, 0.025)
    ]

    for (d0, p0), (d1, p1) in zip(
        anchors[:-1], anchors[1:]
    ):

        if d0 <= day <= d1:

            return p0 + (
                (p1 - p0) *
                (day - d0) /
                (d1 - d0)
            )

    return BASE_D1


for i, user in users.iterrows():

    uid = user["user_id"]
    signup = user["signup_date"]
    group = groups[i]

    push_enabled = user["push_enabled"]
    user_habits = habits_by_user[uid]

    # User engagement propensity
    propensity = rng.lognormal(0, 0.35)
    propensity = np.clip(propensity, 0.45, 1.9)

    # Registration
    add_event(
        uid,
        signup + pd.Timedelta(hours=12),
        "user_registered"
    )

    # Habit creation
    for habit in user_habits:

        add_event(
            uid,
            signup + pd.Timedelta(hours=24),
            "habit_created",
            habit["habit_id"]
        )

    # Notification opt-out
    opt_out = (
        push_enabled and
        rng.random() < (0.10 if group == "Control" else 0.13)
    )

    opt_out_day = (
        int(rng.integers(3, 46))
        if opt_out else None
    )

    # Uninstall
    uninstall = rng.random() < 0.075

    uninstall_day = (
        int(rng.integers(10, 111))
        if uninstall else None
    )

    # Daily activity
    for day in range(1, 121):

        current_date = signup + pd.Timedelta(days=day)

        if current_date > END_OBSERVATION:
            break

        if uninstall_day is not None and day >= uninstall_day:

            if day == uninstall_day:
                add_event(
                    uid,
                    current_date + pd.Timedelta(hours=10),
                    "app_uninstall"
                )

            break

        currently_push_enabled = (
            push_enabled and
            not (
                opt_out_day is not None and
                day >= opt_out_day
            )
        )

        # Notifications
        if currently_push_enabled and user_habits:

            chosen_habit = user_habits[
                rng.integers(len(user_habits))
            ]

            reminder_hour = (
                9 if group == "Control"
                else chosen_habit["scheduled_hour"]
            )

            add_event(
                uid,
                current_date + pd.Timedelta(hours=reminder_hour),
                "notification_sent",
                chosen_habit["habit_id"]
            )

        # App return probability
        p = retention_probability(day) * propensity

        if group == "Personalized" and day == 7:
            if currently_push_enabled:
                p += D7_UPLIFT

        p = np.clip(p, 0, 0.95)

        if rng.random() < p:

            open_time = (
                current_date +
                pd.Timedelta(hours=int(rng.integers(6, 23)))
            )

            add_event(
                uid,
                open_time,
                "app_open"
            )

            # Habit completion
            if user_habits and rng.random() < 0.78:

                habit = user_habits[
                    rng.integers(len(user_habits))
                ]

                add_event(
                    uid,
                    open_time + pd.Timedelta(minutes=15),
                    "habit_completed",
                    habit["habit_id"]
                )

            # Notification opened
            if currently_push_enabled and user_habits:

                if rng.random() < 0.32:

                    add_event(
                        uid,
                        open_time + pd.Timedelta(minutes=5),
                        "notification_opened"
                    )

        # Push opt-out
        if opt_out_day == day:

            add_event(
                uid,
                current_date + pd.Timedelta(hours=11),
                "push_opt_out"
            )


events = pd.DataFrame(event_rows)

events = events.sort_values(
    ["event_time", "user_id"]
).reset_index(drop=True)


# =====================================================
# 6. SAVE CSV FILES
# =====================================================

tables = {
    "users.csv": users,
    "habits.csv": habits,
    "events.csv": events,
    "experiment_assignments.csv": assignments
}

for filename, dataframe in tables.items():

    dataframe.to_csv(
        f"{OUTPUT_DIR}/{filename}",
        index=False
    )


# =====================================================
# 7. DATA VALIDATION
# =====================================================

print("DATASET SUMMARY")
print("-------------------------")

for filename, dataframe in tables.items():

    print(f"{filename}: {len(dataframe):,} rows")

print("\nEXPERIMENT SPLIT")

print(
    assignments["experiment_group"].value_counts()
)

print("\nDATA QUALITY CHECKS")

print(
    "Duplicate users:",
    users["user_id"].duplicated().sum()
)

print(
    "Duplicate events:",
    events["event_id"].duplicated().sum()
)

print(
    "Events with unknown users:",
    (~events["user_id"].isin(users["user_id"])).sum()
)

print(
    "Habits with unknown users:",
    (~habits["user_id"].isin(users["user_id"])).sum()
)

print(
    "Latest event:",
    events["event_time"].max()
)


# =====================================================
# 8. ZIP ALL FILES
# =====================================================

with zipfile.ZipFile(
    "habitly_synthetic_dataset.zip",
    "w",
    zipfile.ZIP_DEFLATED
) as zip_file:

    for filename in tables:

        zip_file.write(
            f"{OUTPUT_DIR}/{filename}",
            arcname=filename
        )

print("\nZIP archive created successfully.")
