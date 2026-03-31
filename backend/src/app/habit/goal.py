# goal.py — Kitab
# Establishes backend/ as the root folder
import sys
import os
import datetime
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *


class Goal:
    """_summary_

    Args:
        goalType (str): Type of the goal, could be 'streak', 'completion', or 'duration'.
        target (int): Target count (for streak/completion) or duration (in days for duration goals).
        (INACTIVE) frequency (int): 1, 2, 3 for Daily, Weekly and Monthly reminder ???? (Implemented)
        streakHolded (bool): Bool value for 'duration' type
        history (bool): List of bool values, True (completed), False (failed)
        start_date (datetime): The start date of the goal.
        end_date (datetime): The end date of the goal (optional?).
        remindMe (bool): Potential bool value for notification option
        progress (int):
    """
    goalType = "placeholder"    # Type of goal ('streak', 'completion', 'duration')
    target = 0                  # Target value to count streak/completion(# of times), duration(days)
    # frequency = 0     # canceled because already exists in habit
    streakHolded = True         # For completion count goals
    remindMe = False
    history = []                # List of bool values, True (completed), False (failed)
    start_date = None
    end_date = None
    isActive = True             # Bool value for active/inactive goal
    progress = 0

    def __init__(self, goalType, target, streakHolded, remindMe, start_date, end_date, isActive):
        """"Goal Constructor"""
        self.goalType = goalType
        self.target = target
        # self.frequency = frequency
        self.streakHolded = streakHolded
        self.remindMe = remindMe
        self.history = []
        self.start_date = start_date
        self.end_date = end_date
        self.isActive = isActive
        self.progress = 0

    def viewGoal(self):
        print(f"Goal Type: {self.goalType}\n"
              f"Target: {self.target}\n"
              f"Progress: {self.progress}/{self.target}\n"
              f"Start date: {self.start_date}\n"
              f"End date: {self.end_date}\n"
              f"streakHolded: {self.streakHolded}, remindMe: {self.remindMe}"
              f"Reminders: {self.remindMe}")

    def setGoal(self, goalType, target, streakHolded, remindMe, start_date, end_date=None):
        """Sets or updates goal attributes."""
        self.goalType = goalType
        self.target = target
        self.streakHolded = streakHolded
        self.remindMe = remindMe
        self.start_date = start_date
        self.end_date = end_date
        self.progress = 0
        self.is_active = True

    def checkGoalAchieved(self):
        """Checks if the goal has been achieved."""
        if self.progress >= self.target:
            self.is_active = False
            self.history.append(True)  # Record success
            print("Goal achieved!")
            return True
        return False

    def breakStreak(self):
        """Breaks the streak and marks it in the history"""
        self.progress = 0
        self.isActive = True
        self.history.append(False)  # Mark failure
        print("Goal progress reset.")

    def incrementStreak(self):
        """Increments the streak progress."""
        if self.is_active:
            self.progress += 1
            self.history.append(True)
            print(f"Streak incremented! Progress: {self.progress}/{self.target}")
            if self.checkGoalAchieved():
                print("Goal achieved!")
        else:
            print("Goal is no longer active.")

    def switchRemindMe(self):
        """Toggles reminder settings for the goal."""
        if self.remindMe is True:
            self.remindMe = False
            print("Reminders turned off")
        else:
            self.remindMe = True
            print("Reminders turned on")
    
    def updateGoalJSON(self):
        """Converts goal data to a dictionary for JSON storage."""
        # TODO: implement saver function in profile.py
        return {
            "goalType": self.goalType,
            "target": self.target,
            "streakHolded": self.streakHolded,
            "remindMe": self.remindMe,
            "history": self.history,
            "start_date": self.start_date.strftime("%Y-%m-%d %H:%M:%S"),
            "end_date": self.end_date.strftime("%Y-%m-%d %H:%M:%S"),
            "progress": self.progress,
            "is_active": self.is_active
        }

    # def loadGoalFromJSON(self, goal_dict):
    #     """Loads goal data from a dictionary"""
    #     # TODO: implement loader function in profile.py
    #     self.goalType = goal_dict["goalType"]
    #     self.target = goal_dict["target"]
    #     self.streakHolded = goal_dict["streakHolded"]
    #     self.remindMe = goal_dict["remindMe"]
    #     self.history = goal_dict["history"]
    #     self.start_date = datetime.datetime.strptime(goal_dict["start_date"], "%Y-%m-%d %H:%M:%S")
    #     self.end_date = datetime.datetime.strptime(goal_dict["end_date"], "%Y-%m-%d %H:%M:%S")
    #     self.progress = goal_dict["progress"]
    #     self.is_active = goal_dict["is_active"]
        
    def to_dict(self):
        """Convert goal data to a dictionary for JSON storage."""
        # ASPEN WAS HERE
        return {
            "goalType": self.goalType,
            "target": self.target,
            "streakHolded": self.streakHolded,
            "remindMe": self.remindMe,
            "history": self.history,
            "start_date": self.start_date.strftime("%Y-%m-%d %H:%M:%S"),
            "end_date": self.end_date.strftime("%Y-%m-%d %H:%M:%S") if self.end_date else None,
            "progress": self.progress,
            "isActive": self.isActive
        }

# def from_dict(cls, goal_dict):
#     """Create a Goal object from a dictionary."""
#     # Is this not a repeat of loadGoal?
#     # ASPEN WAS HERE
#     start_date = datetime.datetime.strptime(goal_dict["start_date"], "%Y-%m-%d %H:%M:%S")
#     end_date = datetime.datetime.strptime(goal_dict["end_date"], "%Y-%m-%d %H:%M:%S") if goal_dict["end_date"] else None
#     goal = cls(goal_dict["goalType"], goal_dict["target"], start_date, end_date, goal_dict["remindMe"])
#     goal.progress = goal_dict["progress"]
#     goal.history = goal_dict["history"]
#     goal.isActive = goal_dict["isActive"]
#     return goal

# def from_dict(goal_dict):
#     """Create a Goal object from a dictionary."""
#     # Is this not a repeat of loadGoal?
#     # ASPEN WAS HERE
#     start_date = datetime.datetime.strptime(goal_dict["start_date"], "%Y-%m-%d %H:%M:%S")
#     end_date = datetime.datetime.strptime(goal_dict["end_date"], "%Y-%m-%d %H:%M:%S") if goal_dict["end_date"] else None
#     goal = Goal(goal_dict["goalType"], goal_dict["target"], goal_dict["streakHolded"],goal_dict["remindMe"] ,start_date, end_date, goal_dict["isActive"])
#     goal.progress = goal_dict["progress"]
#     goal.history = goal_dict["history"]
#     return goal


def loadGoal(goal_dict):
    """Loads goal data from a dictionary"""
    # TODO: implement loader function in profile.py
    # ASPEN WAS HERE

    if not isinstance(goal_dict, dict):
        return {}

    try:
        goalType = goal_dict.get("goalType",'placeholder')
        goalTarget = goal_dict.get("target", 0)
        goalStreakHolded = goal_dict.get("streakHolded", False)
        goalRemindMe = goal_dict.get("remindMe", False)

        goalStart_date = datetime.datetime.strptime(goal_dict.get("start_date", '2001-01-01'), "%Y-%m-%d %H:%M:%S")

        if goal_dict["end_date"]:
            goalEnd_date = datetime.datetime.strptime(goal_dict["end_date"], "%Y-%m-%d %H:%M:%S")
        else:
            goalEnd_date = goal_dict["end_date"]

        goalIs_active = goal_dict.get("is_active", True)

        goal = Goal(goalType, goalTarget, goalStreakHolded, goalRemindMe,
                    goalStart_date, goalEnd_date, goalIs_active)

        goal.history = goal_dict.get("history",[])
        goal.progress = goal_dict.get("progress", 0)

    except Exception as e:
        print(f"Error loading goal: {e}")
        return None
    return goal


def restoreGoal(goalList):

    if not goalList:
        return []

    fixedList = []

    for i, item in enumerate(goalList):
        try:

            restoredGoal = loadGoal(item)

            if restoredGoal is None:
                print(f"Error: loadGoal() returned None for item {i}. Skipping...")
                continue

            fixedList.append(restoredGoal)

        except Exception as e:
            print(f"Unexpected error processing item {i}: {e}")

    return fixedList
