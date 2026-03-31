'''
Author(s): Sam Garcia-Lopez
Date: 2.8.2025

Description:
    This file contains helper functions that are used inside of profile.py
'''
# Establishes backend/ as the root folder
import sys
import os
import smtplib #for handling the recovery email
import random #for generating recovery code
import json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *
from backend.src.app.profile import profile as profile
from backend.src.app.habit import habit as h
from backend.src.app.habit import goal as g


class DummyBloomFilter:
    """Huh?
    """
    def __init__(self):
        self.words = set()

    def checkWord(self, word):
        return word in self.words

    def addWord(self, word):
        self.words.add(word)


def checkSpecials(word):
    """helper function for checking for special chars in password and username

    Args:
        word (_type_): _description_

    Returns:
        _type_: _description_
    """
    for char in word:
        if not char.isalnum():
            return True
    return False

def checkDigitNum(word):
    """helper function for checking for number of digits in password

    Args:
        word (_type_): _description_

    Returns:
        _type_: _description_
    """
    digitCount = 0

    for char in word:
        if char.isdigit() == True:
            digitCount += 1
    return digitCount

def checkUpperLower(word):
    """helper function for checking if there is at least
    one uppercase and one lowercase letter in password

    Args:
        word (_type_): _description_

    Returns:
        _type_: _description_
    """
    upper = False
    lower = False

    for char in word:
        if char.isupper():
            upper = True
        if char.islower():
            lower = True
        if upper and lower:
            return True
    return False

def getProfileByUsername(username: str):
    """
    Load a user profile by username and return a Profile object.
    """
    DEFAULT_DATABASE = os.path.join(backend_data, "userProfile.json")
    if not os.path.exists(DEFAULT_DATABASE):
        print("Error: User database not found.")
        return None

    with open(DEFAULT_DATABASE, "r") as file:
        try:
            userData = json.load(file)
        except json.JSONDecodeError:
            print("Error: Database is corrupted.")
            return None

    for user in userData:
        if user["username"] == username:
            # ASPEN WAS HERE
            # print(f"Profile found for {username}!")

            userProfile = profile.Profile()
            userProfile.userID = user["userID"]
            userProfile.username = user["username"]
            userProfile.password = user["password"]
            userProfile.emailAddress = user["emailAddress"]
            userProfile.notificationsOn = user.get("notificationsOn", True)
            userProfile.profileXp = user["profileXp"]
            userProfile.profileLevel = user["profileLevel"]
            userProfile.habitList = user["habitList"]
            
            # userProfile.lockedCounter = user["lockedCounter"]
            # userProfile.lockedTime = user["lockedTime"]
            userProfile.habitList = restoreHabits(userProfile.habitList)
            # print(userProfile.habitList)


            # print(f"TEST: LIST OF HABITS: {userProfile.habitList}")
            userProfile.achievements = user["achievements"]

            return userProfile

    print("Error: Username not found.")

def getProfileByEmail(emailAddress: str):
    """
    Load a user profile by username and return a Profile object.
    """
    DEFAULT_DATABASE = os.path.join(backend_data, "userProfile.json")
    if not os.path.exists(DEFAULT_DATABASE):
        print("Error: User database not found.")
        return None

    with open(DEFAULT_DATABASE, "r") as file:
        try:
            userData = json.load(file)
        except json.JSONDecodeError:
            print("Error: Database is corrupted.")
            return None

    for user in userData:
        if user["emailAddress"] == emailAddress:
            print(f"Profile found for {emailAddress}!")

            userProfile = profile.Profile()
            userProfile.userID = user["userID"]
            userProfile.username = user["username"]
            userProfile.password = user["password"]
            userProfile.emailAddress = user["emailAddress"]
            print(f"Email found for {userProfile.emailAddress}!")
            userProfile.notificationsOn = user.get("notificationsOn", True)
            userProfile.profileXp = user["profileXp"]
            userProfile.profileLevel = user["profileLevel"]
            userProfile.habitList = user["habitList"]
            
            # userProfile.lockedCounter = user["lockedCounter"]
            # userProfile.lockedTime = user["lockedTime"]
            userProfile.habitList = restoreHabits(userProfile.habitList)
            # print(userProfile.habitList)


            # print(f"TEST: LIST OF HABITS: {userProfile.habitList}")
            userProfile.achievements = user["achievements"]

            return userProfile

    print("Error: Email Address not found.")


# def restoreHabits(habitList):
#         fixedList = []
#         # you DEMON PRINT STATEMENT AHHHH
#         # print(habitList)
#         for item in habitList:
#             # ASPEN WAS HERE
#             print(f"item type: {type(item)}")
#             restoredHabit = h.loadHabit(item)
#             print(restoredHabit.habitName)
#             fixedList.append(restoredHabit)

#         # print(fixedList)
#         return fixedList

def restoreHabits(habitList):
    fixedList = []
    for i, item in enumerate(habitList):
        try:
            # print(f"Processing item {i}: type={type(item)}, content={item}")

            restoredHabit = h.loadHabit(item)

            if restoredHabit is None:
                print(f"Error: loadHabit() returned None for item {i}. Skipping...")
                continue  # Skip this item

            # print(f"Loaded habit {i}: {restoredHabit.habitName}")  # Debugging
            fixedList.append(restoredHabit)

        except Exception as e:
            print(f"Unexpected error processing item {i}: {e}")

    return fixedList


def calculateLevel(userXP: int) -> int:
    """Calculate a user's profile level  
    based on their current XP, divided by 1000.
    """
    PROFILE_LEVEL_DIVISOR = 1000
    return userXP // PROFILE_LEVEL_DIVISOR

# -------------------------- Helper for sending the email for resetting a password--------------------------
def sendRecoveryEmail(emailAddress):
    """
    generates a random six-digit recovery code and sends it
    to the email address associated with the user's profile.

    returns True if the user inputs the correct recovery code,
    and returns false if the user wants to go back to
    whatever function comes before this so they can send the code again
    """
    #generate the recovery code
    recoveryCode = random.randint(100000,999999)

    #kitabhabittracker@gmail.com is an email address I made specifically for this purpose
    hostEmailAddress =  "kitabhabittracker@gmail.com"
    #this is the 16-digit app password google provides
    # so you can send emails through another program
    hostEmailPassword = "pqka klss stuc gmqw "

    #initiate connection to the gmail SMTP server
    s = smtplib.SMTP("smtp.gmail.com", 587)
    s.starttls()
    s.ehlo("smtp.gmail.com")
    s.login(hostEmailAddress,hostEmailPassword)

    #compose the message
    message = f"""\

    Your password reset code is {recoveryCode}
    """

    s.sendmail("kitabhabittracker@gmail.com", emailAddress, message) #send message
    s.quit #close connection

    print(f"Recovery code sent to {emailAddress}!\n"
          "Make sure to check your spam/junk folder.\n")

    while True:
        try:

            confirmCode = int(input("Please enter the recovery code. Enter 0 to return: "))

            if confirmCode == recoveryCode:
                print("TEST: correct code")
                return True
            elif confirmCode == 0:
                return False
            else:
                print(f"Incorrect input! Please enter the recovery code sent to {emailAddress}")

        except ValueError:
            print("Invalid input. Enter numbers only.")


def main():

    habitDict={
                "habitName": "Homework",
                "description": "Make sure to do your homework",
                "startDate": "2025-03-15 13:39:12",
                "endDate": 0,
                "userID": 16,
                "frequency": "FREQUENCY PLACEHOLDER",
                "isShared": True,
                "streak": None,
                "lastLogged": None,
                "goalList": []
            }
    habitList=[habitDict]
    restoredHabits = restoreHabits(habitList)
    print(restoredHabits)
    
    pass



if __name__ == "__main__":
    main()
