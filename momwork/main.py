import matplotlib.pyplot as plt
from datetime import datetime

GOAL_RATE = 25  # pallets per hour

# -----------------------
# Quarter Time Windows
# -----------------------
quarters = {
    "Q1": ("17:30", "19:30"),
    "Q2": ("19:45", "22:00"),
    "Q3": ("22:30", "01:15"),
    "Q4": ("01:30", "04:00")
}


def hours_between(start, end):
    fmt = "%H:%M"
    start_time = datetime.strptime(start, fmt)
    end_time = datetime.strptime(end, fmt)

    if end_time < start_time:  # crosses midnight
        end_time = end_time.replace(day=start_time.day + 1)

    return (end_time - start_time).total_seconds() / 3600


# -----------------------
# User Input
# -----------------------
quarter = input("Enter quarter (Q1, Q2, Q3, Q4): ").upper()

if quarter not in quarters:
    print("Invalid quarter.")
    exit()

num_drivers = int(input("How many drivers? "))

drivers = []

for i in range(num_drivers):
    print(f"\nDriver {i + 1}")
    name = input("Driver name: ")
    pallets = int(input("Pallets completed: "))

    drivers.append({
        "name": name,
        "pallets": pallets
    })

barriers = input("\nEnter barriers (if none, type 'None'): ")
bridge_notes = input("Enter bridge notes (if none, type 'None'): ")

# -----------------------
# Calculations
# -----------------------
start_time, end_time = quarters[quarter]
hours_worked = hours_between(start_time, end_time)

total_goal_pallets = hours_worked * GOAL_RATE * num_drivers
total_actual_pallets = sum(d["pallets"] for d in drivers)

labels = []
sizes = []

for d in drivers:
    percent_of_total_goal = (d["pallets"] / total_goal_pallets) * 100

    labels.append(
        f"{d['name']}\n"
        f"Pallets: {d['pallets']}"
    )
    sizes.append(d["pallets"])

# Remaining (unmet) goal slice
remaining_goal = max(total_goal_pallets - total_actual_pallets, 0)

if remaining_goal > 0:
    labels.append("Remaining Goal")
    sizes.append(remaining_goal)

# -----------------------
# Goal Status
# -----------------------
if total_actual_pallets > total_goal_pallets:
    goal_status = "EXCEEDED"
elif total_actual_pallets == total_goal_pallets:
    goal_status = "ACHIEVED"
else:
    goal_status = "UNDERMINED"

# -----------------------
# Plot
# -----------------------
plt.figure(figsize=(10, 10))

plt.pie(
    sizes,
    labels=labels,
    autopct=lambda p: f"{p:.1f}%" if p > 0 else "",
    startangle=140
)

plt.title(
    f"{quarter} Goal Completion\n"
    f"Total Goal: {total_goal_pallets:.0f} pallets",
    fontsize=14
)

plt.axis('equal')

summary_text = (
    f"Quarter: {quarter}\n"
    f"Goal Pallets: {total_goal_pallets:.0f}\n"
    f"Total Pallets Completed: {total_actual_pallets}\n"
    f"Goal Status: {goal_status}\n\n"
    f"Barriers:\n{barriers}\n\n"
    f"Bridge Notes:\n{bridge_notes}"
)

plt.figtext(
    0.5, -0.18,
    summary_text,
    wrap=True,
    horizontalalignment='center',
    fontsize=10
)

plt.tight_layout()
plt.show()
