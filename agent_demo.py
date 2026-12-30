# Simple Agent Demo

while True:
    try:
        GOAL = int(input("Enter your weekly study goal (hours): "))
        if GOAL > 0:
            break
        else:
            print("Please enter a positive number.")
    except ValueError:
        print("Invalid input! Please enter a number.")
timetable = {}

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

for day in days:
    while True:
        try:
            hours = int(input(f"Enter free hours for {day}: "))

            if hours >= 0:
                break
            else:
                print("Please enter 0 or a positive number.")

        except ValueError:
            print("Invalid input! Please enter a number.")

    timetable[day] = hours
plan = {}
remaining = GOAL

for day in sorted(days, key=lambda day: timetable[day], reverse=True):
    if remaining == 0:
        break

    free = timetable[day]
    use = min(free, remaining)

    if use:
        plan[day] = use
        remaining -= use

    print(f"{day}: free {free} h, planned {use} h, still needed {remaining} h")

print("Plan:", plan)
print("Check:", "goal met" if remaining == 0 else "goal NOT met")

if input("Save this plan? (yes/no) ").strip().lower() == "yes":
    with open("study_plan.txt", "w", encoding="utf-8") as file:
        file.write(str(plan))
    print("Saved to study_plan.txt")
else:
    print("Nothing saved. The person decides.")
