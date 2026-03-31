''' 
File: leaderboard.py  
Date: 3.3.2025  
Author(s): Aspen Frazee  

Description:  
    Imports the database containing user profiles.  
    Users with a profile level of at least level one are eligible to be ranked on the leaderboard.  
    Ranks are determined by users' level. If multiple users have the same level,  
    the number of achievements completed breaks the tie.  
    If mutliple users have the same level and number of achievements,  
    tie is broken by user order in the database.  

'''
import os
import sys
import json
# Directs to the database
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import backend_data
from backend.data import dataManager as dm
from backend.src.app.printer import Borders, pause, F, B, S, C

class Leaderboard:
    """Determines the leaderboard for all registered users with a profile level of 1 of higher.  
    Rank is determined by profile level, number of achievement, and senority, in that order.  
    """
    # _DEFAULT_DATABASE = os.path.join(backend_data, "userProfile.json")
    datamanager = dm.DataManager()

    def __init__(self):
        """userRanks - key: rank, value: ('username', (profile level, number of achievements))  
        Used to generate the leaderboard and also used by the Achievement class  
        to determine if users meet certain achievement requirements.
        """
        self.userRanks = {}

    def _getProfile(self) -> dict:
        """Private method.  
        Iterates over the list of user data generated from the userProfile.json file.  
        Adds the list of users with a profile level >=  1 to a dictionary.  
        Returns:
            dict: key: username, value: (profileLevel, achievementNum)
        """
        userData = []
        userDict = {}

        userData = self.datamanager.loadFromJSON()


        for user in userData:
            achievementNum = 0
            username = user.get('username')
            profileLevel = user.get('profileLevel', 0)
            # If there are no completed achievements, assigns as an empty list
            achievements = user.get('achievements', {"None": False})

            for key, value in achievements.items():
                if value == True:
                    achievementNum += 1

            if username and profileLevel > 0:
                userDict[username] = (profileLevel, achievementNum)
            elif username == '':
                print("Warning: A user entry is missing a username and was skipped.")

        if not userDict:
            print("No valid user profiles found.")
            return userDict
        return userDict

    def _determineRank(self) -> dict:
        """Private method.  
        Sorts the user dictionary and assigns the users to a dictionary based on  
        individual user's stats: profile level and the number of acheivements completed.  
        Returns:
            dict: key: rank, value: (username, stats)
        """
        userRank = {}
        userDict = self._getProfile()
        # Sorts the dictionary of users by their profile level
        # and number of achievements in decending order.
        sortedUsers = sorted(userDict.items(), key=lambda x: (x[1][0], x[1][1]), reverse=True)
        # Adds sorted users to a dictionary with the key as their rank.
        for rank, (username, stats) in enumerate(sortedUsers, start=1):
            userRank[rank] = (username, stats)

        return userRank

    def displayLeaderboard(self) -> None:
        """Generates and displays the leaderboard based on current users' profile levels  
        and number of completed achievements.  
        To be used called in App.py
        """
        print()
        self.userRanks = self._determineRank()
        # Output formatting for the leaderboard
        cstr = 'LEADERBOARD'
        print(Borders.TL + Borders.H * 51 + Borders.TR)
        print(Borders.V + S.BRIGHT + cstr.center(51, ' ') + S.RESET_ALL + Borders.V)
        # Author: Geeks for Geeks
        # Date: 06, Sep, 2024
        # Title: 'Python program to print the dictionary in table format'
        # Type: Source code
        # Link: www.geeksforgeeks.org/python-program-to-print-the-dictionary-in-table-format/
        print(f"├{'─'*12:^12}┬{'─'*12:^12}┬{'─'*12:^12}┬{'─'*12:^12}┤")
        print(f"│{'RANK':^12}│{'USER':^12}│{'LEVEL':^12}│{'ACHIEVEMENTS':^12}│")
        print(f"├{'─'*12:^12}┼{'─'*12:^12}┼{'─'*12:^12}┼{'─'*12:^12}┤")
        # Prints the users and the users' stats formatted to the leaderboard.
        for rank, value in self.userRanks.items():
            username, points = value
            profileLevel, achievementNum = points
            print(f"│{rank:^12}│{username:^12}│{profileLevel:^12}│{achievementNum:^12}│")
        print(f"├{'─'*12:^12}┴{'─'*12:^12}┴{'─'*12:^12}┴{'─'*12:^12}┤")
        print(Borders.V + S.BRIGHT + "Press any key to continue...".center(51, ' ') + S.RESET_ALL + Borders.V)
        print(Borders.BL + Borders.H * 51 + Borders.BR)
        pause()

    def getUserRanks(self) -> dict:
        """Getter for self.userRanks  
        Returns:
            dict: key: rank, value: ('username', (profileLevel, achievementNum))
        """
        self.userRanks = self._determineRank()
        return self.userRanks

# print("TESTING LEADERBOARD.PY")
# lb = Leaderboard()
# lb.displayLeaderboard()
