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
def main():

    testUser = getProfileByUsername("Samuel")

    #TEST_APP SETUP 
############################################################################################################################
    testApp = app.HabitTrackerApp()
    testApp.currentUser = testUser
    testApp.currentUser.storeProfile()
    print("Leaderboard Test: This test will focus on a user named AverageJoe, they will first be level 1, then 4, then finally 10")
    print("The leaderboard will be displayed after each level up and should be updated accordingly in order to pass the test\n") 


    #INITIAL LEADERBOARD TEST 
    print(f"\nExpected Result: 1.Ben 2.Megan 3.{testApp.currentUser.username} \n")
    print("Actual Result: ")
    testApp.accessLeaderboard()

    #USER LEVELS UP
    testApp.currentUser.gainXP(1000)
    testApp.currentUser.storeProfile()

    print(f"Expected Result: 1.Ben 2.{testApp.currentUser.username} 3.Megan \n")
    print("Actual Result: ")
    testApp.accessLeaderboard()

    #USER LEVELS UP TO NUMBER 1 SPOT
    testApp.currentUser.gainXP(10000)
    testApp.currentUser.storeProfile()

    print(f"Expected Result: 1.{testApp.currentUser.username} 2.Ben 3.Megan \n")
    print("Actual Result: ")
    testApp.accessLeaderboard()

    #RESET PROFILE XP AND LEVEL
    testApp.currentUser.profileXp = 1000
    testApp.currentUser.profileLevel = 1
    testApp.currentUser.storeProfile()

if __name__ == "__main__":
    main()
