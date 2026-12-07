import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

def add_session():
    try:
        day = int(input("Enter day (1-7): "))
        subject = input("Enter subject: ")
        minutes = int(input("Enter minutes studied: "))

        if day < 1 or day > 7:
            print("Invalid day!")
            return

        if minutes <= 0:
            print("Minutes must be positive!")
            return

        if subject.strip() == "":
            print("Subject cannot be empty!")
            return

        session = StudySession(day, subject, minutes)

        with open("study_log.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([session.day, session.subject, session.minutes])

        print("Study session saved successfully!")

    except ValueError:
        print("Please enter valid whole numbers.")

def view_sessions():
    try:
        with open("study_log.csv", "r") as f:
            reader = csv.reader(f)

            print("\nDay | Subject | Minutes")

            for row in reader:
                print(row[0], "|", row[1], "|", row[2])

    except FileNotFoundError:
        print("No saved study sessions found.")

def show_summary():
    try:
        df = pd.read_csv("study_log.csv", header=None,
                         names=["Day", "Subject", "Minutes"])

        if df.empty:
            print("No study sessions found.")
            return

        minutes = np.array(df["Minutes"])

        print("\n===== STUDY SUMMARY =====")
        print("Total study time:", np.sum(minutes), "minutes")
        print("Average session:", format(np.mean(minutes), ".2f"), "minutes")
        print("Longest session:", np.max(minutes), "minutes")

        print("\nTotal minutes by subject:")
        print(df.groupby("Subject")["Minutes"].sum())

        print("\nTotal minutes by day:")
        print(df.groupby("Day")["Minutes"].sum())

    except FileNotFoundError:
        print("No saved study sessions found.")

def display_charts():
    try:
        df = pd.read_csv("study_log.csv", header=None,
                         names=["Day", "Subject", "Minutes"])

        if df.empty:
            print("No study sessions found.")
            return

        subject = df.groupby("Subject")["Minutes"].sum()
        day = df.groupby("Day")["Minutes"].sum()

        plt.figure(figsize=(7, 5))
        plt.bar(subject.index, subject.values, color="pink")
        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Minutes Studied")
        plt.tight_layout()
        plt.savefig("subject_chart.png")
        plt.show()
        plt.close()

        plt.figure(figsize=(7, 5))
        plt.plot(day.index, day.values, marker="o", color="purple")
        plt.title("Total Study Time by Day")
        plt.xlabel("Day")
        plt.ylabel("Minutes Studied")
        plt.xticks(day.index)
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("daily_chart.png")
        plt.show()
        plt.close()

        print("Charts saved successfully!")

    except FileNotFoundError:
        print("No saved study sessions found.")

def menu():
    print("\n===== WEEKLY STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View Saved Sessions")
    print("3. Show Study Summary")
    print("4. Display Charts")
    print("5. Exit")

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_session()

    elif choice == "2":
        view_sessions()

    elif choice == "3":
        show_summary()

    elif choice == "4":
        display_charts()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
