import datetime
import os

HABIT_FILE = "habits.txt"
PROGRESS_FILE = "progress.txt"

# Step 1: Load habits
def load_habits():
    if os.path.exists(HABIT_FILE):
        with open(HABIT_FILE, 'r') as file:
            return [line.strip() for line in file.readlines()]
    return []

# Step 2: Save new habits
def save_habits(habits):
    with open(HABIT_FILE, 'w') as file:
        for habit in habits:
            file.write(habit + '\n')

# Step 3: Track today's progress
def track_habits(habits):
    today = datetime.date.today().isoformat()
    progress = []

    print(f"\n🗓️  Habit Check-in for {today}")
    for habit in habits:
        done = input(f"Did you complete '{habit}' today? (y/n): ").lower()
        status = "Done" if done == 'y' else "Missed"
        progress.append(f"{today} | {habit} : {status}")

    # Save progress
    with open(PROGRESS_FILE, 'a') as file:
        for line in progress:
            file.write(line + '\n')

    print("\n✅ Today's tracking saved!")

# Step 4: View Progress
def view_progress():
    if os.path.exists(PROGRESS_FILE):
        print("\n📈 Your Habit Progress:\n")
        with open(PROGRESS_FILE, 'r') as file:
            print(file.read())
    else:
        print("No progress recorded yet.")

# Step 5: Main Menu
def main():
    while True:
        print("\n🎯 HABIT TRACKER")
        print("1. View Habits")
        print("2. Add Habits")
        print("3. Track Today's Habits")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            habits = load_habits()
            if habits:
                print("\n📝 Your Habits:")
                for h in habits:
                    print("- " + h)
            else:
                print("No habits found.")
        elif choice == '2':
            habits = load_habits()
            new_habit = input("Enter a new habit: ")
            habits.append(new_habit)
            save_habits(habits)
            print("Habit added!")
        elif choice == '3':
            habits = load_habits()
            if habits:
                track_habits(habits)
            else:
                print("Add habits first.")
        elif choice == '4':
            view_progress()
        elif choice == '5':
            print("Bye da thambi! Keep up the good habits 🫶")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
