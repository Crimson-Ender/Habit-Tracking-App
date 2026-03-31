import json
import sys
import os

# Adjust path to find app.py correctly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src/app/")))

from app import HabitTrackerApp  # Import app.py after adjusting path

def test_displayNewsSummary():
    app = HabitTrackerApp()
    
    print("\nRunning News Summary Test...\n")
    
    # Load test data
    userProfileTestData = [
        {
            "userID": 1,
            "username": "Megan",
            "goalList": ["Drink Water", "Exercise Daily"],
            "unlockedAchievements": ["Consistency Champion"],
            "habitList": [
                {"habitName": "Exercise", "isShared": True},
                {"habitName": "Meditation", "isShared": False}
            ]
        },
        {
            "userID": 2,
            "username": "Ben",
            "goalList": ["Read Books"],
            "unlockedAchievements": ["Bookworm"],
            "habitList": [
                {"habitName": "Reading", "isShared": True},
                {"habitName": "Journaling", "isShared": False}
            ]
        },
        {
            "userID": 3,
            "username": "Natasha",
            "goalList": [],
            "unlockedAchievements": [],
            "habitList": [
                {"habitName": "Running", "isShared": False}
            ]
        }
    ]
    
    # Ensure the data directory exists
    data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../data"))
    os.makedirs(data_dir, exist_ok=True)

    # Save test data to userProfile.json
    userProfilePath = os.path.abspath(os.path.join(os.path.dirname(__file__), "../data/userProfile.json"))
    print(f"\n✅ Saving test data to: {userProfilePath}")

    # Save test data
    with open(userProfilePath, "w") as file:
        json.dump(userProfileTestData, file, indent=4)

    # Verify file exists after writing
    if os.path.exists(userProfilePath):
        print("✅ userProfile.json successfully saved.")
    else:
        print("❌ ERROR: userProfile.json NOT found after saving.")

    # Call the summary function
    app.displayNewsSummary()

# Run the test
if __name__ == "__main__":
    test_displayNewsSummary()
