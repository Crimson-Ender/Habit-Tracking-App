''' 
File: profile.py
Date: 1.17.2025
Author(s): Sam Garcia-Lopez, Natalia Zaitseva

Description:
    This Profile class manages a user's profile including, username, password, user ID, and other 
    important user data. This class can be used to create, delete, and manage user profiles.
'''
import sys
import os
import re
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
#check the platform first
if sys.platform == "win32":
    from backend.pkgs.bcryptWindows import _bcrypt as bcrypt
else:
    import bcrypt
from backend.config import backend_data
from backend.config import *

from backend.data import dataManager as datamanager

from backend.src.app.profile import profileHelpers as profileHelpers
from backend.src.app.habit import habit as habit
from backend.src.monitor.monitor import cq
from backend.src.app.game import achievement as achievement
#CHANGE WHEN ADDED TO PKGS AND CONFIG FILE
from backend.pkgs.validate_email_address import validate_email_address as validate_email
#from backend.config import validate_email
from backend.src.app.printer import MenuPrinter, clear_screen, pause
menu = MenuPrinter()
class Profile:
    '''
    Description:  
        The Profile class keeps the user's basic information intact  
        and allows for easy access to the user's profile.  
        User profile must have a unique username and strong passowrd  
        that must be stored efficently and securely inside  
        of our database (in this case it may just be a json file).  
        This class also features a delete_profile method  
        that will delete the user's profile from the system. 
    '''
    _DEFAULT_DATABASE = os.path.join(backend_data, "userProfile.json")
    datamanager = datamanager.DataManager()

    def __init__(self):
        """_summary_
        """
        self.userID = None #We need a way to generate a unique user ID,
        # perhaps using the username since it already always unqiue?
        self.username = None #This is updated by calling validateUsername()

        self.password = None #This is updated by calling encryptPassword()


        self.emailAddress = None #placeholder value
        self.notificationsOn = True

        self.profileXp = 0
        self.profileLevel = 0

        self.achievements = {
            "Leader": False,
            "Challenger": False,
            "Streak Keeper": False,
            "Creature of Habit": False,
            "Goal!": False
        }
        self.habitList = []
        self.goalList = []
        self.lockedTime = None
        self.lockedCounter = 0

    def __str__(self):
        """Str for user  
        Returns:
            str: username
        """
        return self.username

    def __del__(self): 
        #DESTRUCTOR THAT IS BEING CALLED BY ITSELF
        #no reason to be used
        pass

    def deleteProfile(self):
        """Deleter for Profile objects
        """
        confirmation = input("Are you sure you want to delete your profile permanently?(yes/no): ")
        if confirmation.lower() in ['yes', 'y']:
            # Load all profiles from JSON (ensure this returns a list of dictionaries)
            profiles = self.datamanager.loadFromJSON()  
            # Filter out only the current user's profile
            updatedProfiles = [p for p in profiles if p.get("userID") != self.userID]
            
            if len(updatedProfiles) == len(profiles):
                print(f"Profile {self.username} not found in the database. No deletion performed.")
                return False
            else:
                self.datamanager.saveToJSON(updatedProfiles)
                print(f"Profile {self.username} deleted successfully from the database.")
                return True
        else:
            print(f"Profile {self.username} deletion cancelled.")
            return False
        return True

    def validateUsername(self, debug=False):
        '''
        This method makes sure that the username has the correct format of only Latin letters [a-Z], symbols - 
        and  _, and digits 0-9. It also ensures the username is between 4-16 characters long and that the username 
        is not already taken.
        '''
        invalid = True
        allowedChars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_-0123456789")

        while invalid:
            username = input("Please enter a user name: ")
            charsNumber = len(username)

            if not all(char in allowedChars for char in username):
                if debug:
                    return 'SYM'
                print("The user name can contain only Latin letters [a-Z],"
                      "symbols - and  _, and digits 0-9. Try again.")
                

            elif(charsNumber < 4 or charsNumber > 16):
                if debug:
                    return 'LEN'
                print("The user Name should be 4-16 charactes. Try again.")

            elif self.findUsername(username) is True:
                print("That username is already taken!")
            else:
                return username

    def findUsername(self, username):
        """_summary_

        Args:
            userID (_type_): _description_

        Returns:
            _type_: _description_
        """
        #load json
        profiles = self.datamanager.loadFromJSON()
        for profile in profiles:
            if profile.get("username") == username:
                return True
        return False
            

    def validateEmail(self):
        while True:
            emailInput = input("Please enter an email: " )
            if validate_email.validate_email(emailInput):
                return emailInput
            else:
                print("Invalid email. Try again")


    def _validatePassword(self):
        '''
        This method ensures that the password is between 8-16 characters long, contains at least 3 numbers, a special characater
        and at least one upper and lower case letter. 
        
        WARNING: This method is NOT meant to be used on its own and is instead designed to be 
        passed on to the encryptPassword method.
        '''
        invalid = True
        while invalid:
            inputPassword = input("Please enter a password: " )

            if (len(inputPassword) < 8) or (len(inputPassword) > 16):
                print("Password must be between 8 and 16 characters")

            elif (profileHelpers.checkDigitNum(inputPassword) < 3) or (not
                    profileHelpers.checkSpecials(inputPassword)):
                print("Password must contain at least 3 numbers and 1 special character")

            elif not profileHelpers.checkUpperLower(inputPassword):
                print("Password must contain at least one upper and one lower case letter")

            else:
                invalid = False
        return inputPassword

    def _generateUserID(self):
        """Generates a userID for persistance.
        """
        #if database is empty, start counting with 1, otherwise count up profiles
        profiles = self.datamanager.loadFromJSON()
        if not profiles:
            return 1
        else:
            new_id = max(int(profile.get("userID", 0)) for profile in profiles) + 1
            return new_id

    def encryptPassword(self):
        '''
        This method encrypts the password using bycrypt and stores it in self._password.
        This is the method that should be called when making a new password. 
        '''
        #shell have to pip install bcrypt

        password = self._validatePassword()
        #creates array of bytes
        passwordBytes = password.encode('utf-8')
        #generating salt
        salt = bcrypt.gensalt()
        #STORE IN DATABASE
        ecnryptedPasswordHash = bcrypt.hashpw(passwordBytes, salt) 

        self._password = ecnryptedPasswordHash
        return ecnryptedPasswordHash

        #comparing passwords, use for login later
        #if bcrypt.checkpw(passwordInput, ecnryptedPasswordHash):
            #print("It Matches!")
        #else:
            #print("It Does not Match :(")


    def setNotifPreferences(self):
        """Extremely simple user input function, needs work.

        Returns:
            str: user's y/n input
        """
        invalidInput = True
        while invalidInput:
            notification_input = input("Would you like to receive notifications? (Y/N): " ).strip().upper()
            if notification_input == "Y" or notification_input == "N":
                invalidInput = False
            else:
                print("Invalid input. Enter (Y/N)")
            
        return notification_input

    def createProfileProperties(self):
        """Assembles profile attributes

        Returns:
            dict: list of profile attributes
        """
        self.userID =  self._generateUserID()

        usernameCheck = self.validateUsername()
        self.username = usernameCheck

        stored_password = self.encryptPassword()
        self.password = stored_password

        self.emailAddress = self.validateEmail()
        self.notificationsOn = self.setNotifPreferences()

        profileDictionary = self.convertToDictionary()
        return profileDictionary

    def convertToDictionary(self):
        """Converts user's input into a dict for storage.

        Returns:
            dict: user's entered attributes
        """
        return {
            "userID": self.userID,
            "username": self.username,
            "password": self.password.decode('utf-8') if
                isinstance(self.password, bytes) else self.password,
            "emailAddress": self.emailAddress,
            "notificationsOn": self.notificationsOn,
            "profileXp": self.profileXp,
            "profileLevel": self.profileLevel,
            "habitList": self.convertHabitsToDict(),
            "achievements": self.achievements,
            "lockedTime": self.lockedTime,
            "lockedCounter": self.lockedCounter
        }

    def convertHabitsToDict(self):
        jsonList = []
        for item in self.habitList:
            if not isinstance(item, dict):
                jsonList.append(item.convertHabitToDictionary(item))
            else:
                jsonList.append(item)

        return jsonList


    def viewProfile(self):
        """Displays profile information.
        """
        menu.printMenu("Profile Information",
            f"Username: {self.username}",
            f"User ID: {str(self.userID)}",
            f"Email Address: {self.emailAddress}",
            f"Notitifications Enabled: {self.notificationsOn}",
            f"User Level: {self.profileLevel}",
            f"XP: {self.profileXp}",
            back_footer=True,
            back_label="Press any key to continue...",
            starting_num=None
        )

        pause

    def editProfile(self):
        """Edit profile menu
        """
        self.viewProfile()
        while True:

            menu.printMenu( "Edit Profile",
                "Change username",  
                "Change password",  
                "Change email address",  
                "Change notification preferences",  
                "Export Profile",
                back_footer=True
            )
            
            try:
                userInput = int(input("Enter the menu selection "
                    "by entering the cooresponding number: "))
                
                if 0 <= userInput <= 5:
                    match userInput:
                        case 1:
                            self.username = self.validateUsername()
                        case 2:
                            #do not have a password change function yet, will get that figured out
                            self.changePassword()
                        case 3:
                            self.emailAddress = self.validateEmail()
                        case 4:
                            self.notificationsOn = self.setNotifPreferences()
                        case 5:
                            self.datamanager.export_user_data(self)
                        case 0:
                            break

                else:
                    menu.buffer("Invalid input, please enter a number from 1 to 5\n")

            except ValueError:
                menu.buffer("Invalid input. Enter numbers only.")

    def changePassword(self):
        """
        """

        #prompt the user to send an email to their recovery email
        while True:
            try:
                userInput = str(input(f"Send a password reset code to {self.emailAddress}? (Y/N): ")
                                ).upper()

                if userInput == "Y":
                    break
                elif userInput == "N":
                    return
                else:
                    print("Please input Y or N to indicate selection.")
            except ValueError:
                print("Please input Y or N to indicate selection.")

        #send the recovery email to the user's recovery email
        while True:
            if profileHelpers.sendRecoveryEmail(self.emailAddress) is True:
                self._password = self.encryptPassword()
                return
            else:
                while True:
                    userInput = str(input("Resend recovery code? (Y/N): ")).upper()

                    if userInput == "N":
                        print("Password was not changed.\n")
                        return
                    elif userInput == "Y":
                        print("Sending a new code.\n")
                    else:
                        print("Please input Y or N to indicate selection.")

    #to save data into json file
    def storeProfile(self):
        """_summary_
        """
        existingProfiles = self.datamanager.loadFromJSON()
        newProfile =  self.convertToDictionary()

        existingUser = None
        for profile in existingProfiles:
            if profile['username'] == newProfile['username']:
                existingUser = profile
        
        if existingUser:
            existingUser.update(newProfile)
        else:
            existingProfiles.append(newProfile)
        self.datamanager.saveToJSON(existingProfiles)

    #to access and load one profile when the user logs in
    def loadProfile(self, userID):
        """_summary_

        Args:
            userID (_type_): _description_

        Returns:
            _type_: _description_
        """
        #load json
        profiles = self.datamanager.loadFromJSON()
        for profile in profiles:
            if profile.get("userID") == userID:
                return profile
        print("Profile not found.")
        return {}


    #------------------------------------------------------ LEVEL UP FUNCTIONS -----------------------------------------------------
    def gainXP(self, xp: int):
        '''
        Adds XP to the user and levels up the user if they have enough XP.
        '''
        self.profileXp += xp
        print(f"{xp} XP awarded! Total XP is now {self.profileXp}.")
        self.profileLevel = self.profileXp // 1000
        return


                        
     # ----------------------------------------------------- USER HABIT FUNCTIONS -----------------------------------------------------
    # Is this the best place for these? are these not helper functions?
    def addHabit(self):
        """Adds habit to the profile
        """
        newHabit = habit.createHabit(self.userID, self.habitList)
        if newHabit is None:
            return newHabit
        else:
            self.habitList.append(newHabit)

    def manageHabits(self):
        """User's Habit Manager
        """
        def getNames():
            for currHabit in self.habitList:
                # HABITS ARE DICTIONARIES
                if isinstance(currHabit, dict):
                    yield currHabit['habitName']
                else:
                    #HABITS ARE HABIT OBJS
                    yield currHabit.getName()
                    
        while True:
            index = len(self.habitList)

            if index == 0:
                menu.printMenu("Manage Habits", 
                    "You have no habits. Go back and select 'Add a Habit' to create one.",
                    centered=True, 
                    back_footer=True, 
                    back_label="Press any key to continue..."
                )
                pause()
                return
            
            menu.printMenu("Manage Habits", *getNames(),
                back_footer=True
            )

            try:
                userInput = int(input("Enter the menu selection "
                            "by entering the cooresponding number: "))

                if userInput == 0:
                        return
                elif 1 <= userInput <= index:
    
                    existingHabits = self.habitList
                    self.habitList[userInput-1].viewHabit(existingHabits,userInput-1)
                else:
                    menu.buffer(f"Invalid input, please enter a number from 0 to {index}")

            except ValueError:
                menu.buffer("Invalid input. Enter numbers only.")

    def removeHabit(self, habit):
        """Removes habit from user's profile.  
        NOT BEING USED  

        Args:
            habit (str? Habit?): specific habit for deletion.
        """
        del habit

        userProfiles = self.datamanager.loadFromJSON()
        #iterate through the profiles and then delete the habit from the habit list belonging to that user 
        for i in range(len(userProfiles)):
            if userProfiles[i].get("userID") == self.userID:
                userProfiles[i].get("habitList").remove(habit)
                cq.removeReminder(habit)
                #save changes to the json file and the self object
                self.datamanager.saveToJSON(userProfiles)
                self.habitList.remove(habit)

        for i, profile in enumerate(userProfiles):
            if profile.get('userID') == self.userID:
                profile.get('habitList').re


    def setHabits(self, habitList: list):
        self.habitList = habitList

    # ----------------------------------------------------- USER GOAL FUNCTIONS -----------------------------------------------------
    # Is this the best place for these? are these not helper functions?
    def addGoal(self, goal):
        """Removes a goal from a habit.  
        Habits should have goal lists that Profile accesses through Habit.

        Args:
            goal (str? Goal?): Goal to remove from a habit.
        """
        #call the method to create a goal
        #there is a chance either this or addHabit is redundant  
        self.goalList.append(goal)


    def removeGoal(self, goal):
        """_summary_

        Args:
            goal (_type_): _description_
        """
        #call the method to delete a goal
        #there is a chance either this or removeHabit is redundant
        self.__goalList.remove(goal)

    # ----------------------------------------------------- GETTERS -----------------------------------------------------

    def getUsername(self) -> str:
        """_summary_

        Returns:
            _type_: _description_
        """
        return self.username

    #will be used in all other classes for database storig and checking for the current user
    def getUserID(self) -> int:
        """_summary_

        Returns:
            _type_: _description_
        """
        return self.userID

    def getProfileLevel(self) -> int:
        """Getter for user's current Profile Level.  
        Returns:
            int: User's current Profile level.
        """
        return self.profileLevel


    def getHabits(self) -> list:
        return self.habitList

    def getGoals(self) -> list:
        """_summary_

        Returns:
            _type_: _description_
        """
        userProfiles = self.datamanager.loadFromJSON()
        #iterate through the profiles and then return the goals belonging to that user
        for i in range(len(userProfiles)):
            if userProfiles[i].get("userID") == self.userID:
                return userProfiles[i].get("goalList")
