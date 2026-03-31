'''
Author(s): Samuel Garcia-Lopez
Date: 3/5/2025

Description:
    This file contains the test for that the leaderboard displays the users in the correct order
    according to their level. 

'''


import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from backend.config import *

from backend.src.app.profile import profileHelpers
from backend.src.app.profile import profile

from backend.src.app import app
from backend.src.app.profile.profileHelpers import getProfileByUsername

from backend.src.app.game.achievement import Achievement


def main():

    testUser = getProfileByUsername("Samuel")

    #TEST_APP SETUP 
############################################################################################################################
    testApp = app.HabitTrackerApp()
    testApp.currentUser = testUser
    testApp.currentUser.storeProfile()
    print("Leaderboard Test: This test will focus on a user named AverageJoe, they will first be level 1, then 4, then finally 10")
    print("The leaderboard will be displayed after each level up and should be updated accordingly in order to pass the test\n") 

    AchievementManager = Achievement(testApp.currentUser)

    #INITIAL ACHIEVEMENTS - SHOULD ONLY HAVE ONE FOR CREATING PROFILE
    print(" --- No Achievements unlocked yet --- \n")
    AchievementManager.displayUnlocks()


    #TEST CREATURE OF HABIT ACHIEVEMENT -----------------------------------------------------------
    print("\n --- Achievement: Creature of habit unlocked ---\n")
        #ADD 5 HABITS TO THE USER PROFILE
    for i in range(5):
        testApp.currentUser.habitList.append(            
            {
                "habitName": "Drink Water",
                "description": "Make sure to drink water",
                "startDate": "2025-03-18 22:46:18",
                "endDate": 0,
                "userID": 1,
                "frequency": {
                    "Type": 1,
                    "Daily": [
                        "00:01"
                    ],
                    "Weekly": "",
                    "Monthly": ""
                },
                "isShared": None,
                "streak": [],
                "lastLogged": 0,
                "goalList": []
            })
    AchievementManager.manageAchievements()
    AchievementManager.displayUnlocks()

    #STREAK ACHEIVEMENT CHECKER ----------------------------------------------------------------------
    print("\n --- Achievement: Streak Keeper unlocked --- \n")
        #MAKE A USER HABIT HAVE A STREAK OF 5
    userHabits = testApp.currentUser.habitList
    for i in range(5):
        if isinstance(userHabits, list):
            userHabits[0].streakLog.append(                        {
                            "date": "2025-03-19 01:25:07",
                            "status": "logged"
                        })
    AchievementManager.manageAchievements()
    AchievementManager.displayUnlocks()

    #GOAL ACHIEVEMENT CHECKER ---------------------------------------------------------------------------------
    print("\n --- Achievment: Goal! unlocked --- \n")
        #ADD FIVE GOALS
    for i in range(5):
        testApp.currentUser.addGoal("I AM A GOAL")
    AchievementManager.manageAchievements()
    AchievementManager.displayUnlocks()


    #TEST LEADER ACHIEVEMENT CHECKER --------------------------------------------------------------------------
    print(" --- Achievement: Leader unlocked --- \n")
    testApp.currentUser.gainXP(1000000)
    testApp.currentUser.storeProfile()

    AchievementManager.manageAchievements()
    AchievementManager.displayUnlocks()



    testApp.currentUser.profileXp = 1000
    testApp.currentUser.profileLevel = 1
    testApp.currentUser.storeProfile()





if __name__ == "__main__":
    main()
