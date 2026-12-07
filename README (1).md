# Weekly Study Time Tracker

## Project Description
The Weekly Study Time Tracker is a menu-driven Python application that helps students record, manage and analyse their weekly study time.

## Program Design
Each study session contains three fields:
- Day (1-7, where 1 represents Monday)
- Subject
- Minutes studied

The program uses functions, loops, conditional statements,
a StudySession class and CSV file handling.

## Menu Options
1. Add Study Session
2. View Saved Sessions
3. Show Study Summary
4. Display Charts
5. Exit

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- CSV File Handling
- Object-Oriented Programming
- Exception Handling

## Setup Instructions

Install the required libraries:

pip install numpy pandas matplotlib

## Run Instructions

Keep study_tracker.py and study_log.csv in the same folder.

Run the following command:

python study_tracker.py

Select an option from the displayed menu.

## Sample Data
The CSV file contains 10 study sessions across
three subjects and five different days.

## Study Summary
- Total study time: 500 minutes
- Average session: 50.00 minutes
- Longest session: 90 minutes

### Subject-wise Study Time
- Python: 240 minutes
- Physics: 145 minutes
- Mathematics: 115 minutes

### Day-wise Study Time
- Monday: 75 minutes
- Tuesday: 105 minutes
- Wednesday: 110 minutes
- Thursday: 75 minutes
- Friday: 135 minutes

## Data Visualization

### Bar Chart
![Subject Chart](subject_chart.png)

### Line Chart
![Daily Chart](daily_chart.png)

## Testing Results

### Test Case 1: Valid Entry
Input: Day 6, Python, 30 minutes
Output: Study session saved successfully!
Result: Passed

### Test Case 2: Invalid Minutes
Input: Day 2, Physics, -20 minutes
Output: Minutes must be positive!
Result: Passed

### Test Case 3: Missing CSV File
Action: Temporarily rename the CSV file and select option 2.
Output: No saved study sessions found.
Result: Passed

The original sample data was restored after testing.

## Observations
1. Python was the most studied subject with 240 minutes,
   while Mathematics had the lowest study time of 115 minutes.
2. Friday recorded the highest daily study time of
   135 minutes, while Monday and Thursday recorded
   the lowest study time of 75 minutes each.

## Conclusion
The application successfully records study sessions,
stores data in a CSV file, calculates study statistics
and generates charts to help students understand
their study habits.
