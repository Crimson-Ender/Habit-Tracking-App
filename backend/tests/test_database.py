"""
test_database.py
Author: Arstanbek Bulanbekov
Date: 3/9/2025
Description: To test case for database
"""

import json
import datetime
from backend.src.app.profile.profile import Profile
from backend.src.app.habit.habit import Habit
from backend.src.app.habit.goal import Goal
from backend.src.app.profile.profileHelpers import ProfileDataManager

# TODO: Finish the test case

def testSaveProfile():
    """Test saving a profile with habits and goals to userProfile.json"""
    profile = Profile()
    profile.username = "testuser"
    profile.emailAddress = "testemail@example.com"
    profile.userID = 7


    # habit1 = Habit("DrinkWater", "Drink a cup of water", 7)
    # profile.__habitList.append(habit1)
    profile.addHabit()
    # habit2 = Habit("Exercise", "Daily Exercise", 7)
    profile.addHabit()
    # profile.__habitList.append(habit2)
    profile.storeProfile()


def testLoadProfile():
    """Test loading a profile with habits and goals from userProfile.json"""
    loaded_profile = Profile()
    loaded_profile.loadProfile("testuser")
    loaded_profile.viewProfile()
    pass


testSaveProfile()
testLoadProfile()
