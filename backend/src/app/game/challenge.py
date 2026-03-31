"""
Author(s): Aspen Frazee, Haddy Alnasser
Date: 2/3/2025
Description: Challenge class for the Habit Tracker App.
             Interacts with the Habit class to generate challenges.
             Interacts with the Achievement class to determine earned achievements.
             Interacts with the Profile Level class to determine earned levels.
"""
# Establishes backend/ as the root folder
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *

#For randomChallenge()
import random

from backend.src.app.profile import profile as p
from backend.src.app.habit import habit as h
from backend.src.app.habit import goal as g
from datetime import datetime, timedelta

class Challenge:
    """
    Class has dictionary of generic challenges, which is used to
    randomly generate challenges to users.
    Returns:
        challengeGoal: returns a Goal object with specialized XP
                       and switches challenge boolean to true.
    """
    challeges = {}

    def __init__(self, currentUser, userHabits: h.Habit):
        self.challGoalName = ""
        self.challGoalFreq = ""
        self.challGoalUser = currentUser
        self.challGoalShared = False
        self.challGoalStreak = 0
        self.challGoalRemind = False

        # Provide a default dummy goal with proper types:
        self.userChallenge = g.Goal(self.challGoalName, 0, False, self.challGoalRemind, None, None, True)

        self.userHabits = userHabits
        # List of Goals
        self.userChallenges = []

    #NOTE: NEED A WAY TO TRACK COMPLETED CHALLENGES AND SETTING THE BOOL TO TRUE

    def getChallenge(self):
        """
        Prompts the user to accept the random user challenge,
        or offers another challenge from the list.
        If challenge is accepted, a new goal is assigned to the user's habit.
        Returns:
            g.Goal: User's challenge goal
        """
        # recursion, if the user doesnt like the challenge, randomChallenge()
        return self.userChallenge.getstr()
    
    def generateChallenges(self):
        """
        Generates a weekly challenge for the given habit.
        For example: "Keep <habitName> on a streak for 7 days"
        """
        challenge_text = f"Keep {self.userHabits.habitName} on a streak for 7 days"
        now = datetime.now()
        # Create a Goal object for the challenge:
        # Parameters: goalType, target, streakHolded, remindMe, start_date, end_date, isActive
        challenge_goal = g.Goal("streak challenge", 7, True, False, now, now + timedelta(days=7), True)
        # Store the challenge description as a dynamic attribute.
        challenge_goal.challenge_text = challenge_text
        self.userChallenges = [challenge_goal]
        return self.userChallenges

    def randomChallenge(self):
        """
        Chooses a random challenge from the generated list.
        """
        if not self.userChallenges:
            self.generateChallenges()
        self.userChallenge = random.choice(self.userChallenges)
        return self.userChallenge

    def completeChallenge(self):
        """
        Marks the challenge as completed and awards XP.
        """
        if getattr(self, 'completed', False):
            print("Challenge already completed.")
            return
        self.completed = True
        # Instead of modifying the XP directly, we call the user's addXP() method.
        self.challGoalUser.gainXP(150)
        print(f"Challenge completed! 150 XP awarded to {self.challGoalUser.username}.")
