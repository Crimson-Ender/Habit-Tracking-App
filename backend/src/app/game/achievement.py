"""
Author(s): Aspen Frazee, Haddy Alnasser, Sam Garcia Lopez
Date: 2/3/2025
Description: Achievement class for the Habit Tracker App.
             Determines which achievements the user has unlocked.
"""
# Establishes backend/ as the root folder
import sys
import os

import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *
from backend.src.app.game import leaderboard as l

class Achievement:
    """
    Achievement class for user profiles. Examines user data and determines
    if the user has met the threshhold for earning an achievement.
    Has default values for achievement threshold to detemine
    user qualifications.
    """
    challenges = 0
    passChallenge = False
    streak = 0
    passStreak = False
    habits = 0
    passHabits = False
    goal = 0
    passGoal = False

    firstPlace = False

    def __init__(self, user):
        """_summary_

        Args:
            User (_type_): _description_
            Leaderboard (_type_): _description_
        """
        self.user = user

    # We also use leaderboard seperately to check if user has reachd first place,
    # if yes, fistPlace = True and user passes achievement
    def _setAchievements(self,leader=None, passChallenge=None, passStreak=None,
                        passHabits=None, passGoal=None):
        """
        Compare user values to achieve attr
        if the user meets requirements, bool switch to True
        need to know if users gains achievements
        if users gained acievements, more XP
        Returns:
            list: list of user's achievements
            int: user's current XP
        """
        XPGained = 0

        if passChallenge and self.user.achievements["Challenger"] == False:
            self.user.achievements["Challenger"] = True
            XPGained += 1000

        if passStreak and self.user.achievements["Streak Keeper"] == False:
            self.user.achievements["Streak Keeper"] = True
            XPGained += 500 

        if passHabits and self.user.achievements["Creature of Habit"] == False:
            self.user.achievements["Creature of Habit"] = True
            XPGained += 300

        if passGoal and self.user.achievements["Goal!"] == False:
            self.user.achievements["Goal!"] = True
            XPGained += 100

        if leader and self.user.achievements["Leader"] == False:
            self.user.achievements["Leader"] = True 
            XPGained += 1500

        if XPGained > 0:
            self.user.gainXP(XPGained)
        return

    def displayUnlocks(self):
        """
        Display the achievements that the user has unlocked
        """
        print("Achievements Unlocked:")
        for key, value in self.user.achievements.items():
            if value is True:
                print(f"{key} ✓")
            else:
                print(f"{key} ✗")
        return

    def manageAchievements(self):
        """
        Manages the achievements for the user
        """
        #NOTE: CHALLENGE AND GOAL ARE NOT YET IMPLEMENTED, THE LOGIC FOR ACHIEVMENT HAPPENS HERE DUE TO IT BEING A REQUIRED STEP BEFORE
        #THE USER CAN SAVE THEIR PROFILE, MEANING THAT ACHIEVEMENT DATA WILLL ALWAYS BE SAVED.
        #NOTE:STREAK MIGHT ALSO NOT BE IMPLEMENTED? NEED TO DO ASAP IF NOT
        

        leader = False
        challenge = False
        streak = False
        habits = False
        goal = False


        #---------------------- LEADER ACHIEVEMENT LOGIC, IF USER IS FIRST PLACE, THEY GET THE ACHIEVEMENT ----------------------
        leaderboard = l.Leaderboard()
        userRanks = leaderboard._determineRank()

        if userRanks[1][0] == self.user.username:
            leader = True
        
        
        #---------------------- HABITS ACHIEVEMENT LOGIC, IF USER HAS 5 HABITS, THEY GET THE ACHIEVEMENT ----------------------
        habitList = self.user.getHabits()
        habitNum = 0

        for habit in habitList:
            habitNum +=1
        
        if habitNum >= 5:
            habits = True

        #---------------------- STREAK ACHIEVEMENT LOGIC, IF USER HAS PASSED 5 STREAKS, THEY GET THE ACHIEVEMENT ----------------------
    
        
        for habit in habitList:
            #NOTE IDK WHY BUT SOMETIMES HABIT IS A DICT AND SOMETIMES IT IS A HABIT OBJECT, NEED TO FIX THIS
            if not isinstance(habit, dict):
                if len(habit.streakLog) >= 5:
                    streak = True
        #---------------------- GOAL ACHIEVEMENT LOGIC, IF USER HAS PASSED 5 GOALS, THEY GET THE ACHIEVEMENT ----------------------
        goalList = self.user.goalList
        
        if len(goalList) >= 5:
            goal = True

        #---------------------- CHALLENGE ACHIEVEMENT LOGIC, IF USER HAS PASSED 5 CHALLENGES, THEY GET THE ACHIEVEMENT ----------------------
        #TO BE IMPLEMENTED

        self._setAchievements(leader=leader, passChallenge=challenge, passStreak=streak, passHabits=habits, passGoal=goal)
        return
    

