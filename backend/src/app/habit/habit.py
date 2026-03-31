# habit.py — Kitab
"""
Author: Max Baker
Updated: 2/9/2025
Description: Habit class for the habit tracker app
"""
import datetime
# Establishes backend/ as the root folder
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *

# import re
from backend.src.app.habit import frequency as freq
from backend.src.app.game import streak as s
from backend.src.app.habit import goal as g
from backend.data import dataManager as datamanager

class Habit:
    """_summary_

    Returns:
        _type_: _description_
    """
    datamanager = datamanager.DataManager()
    globalRuntimeCount = 0
    """
    Defines a global counter for habit objects that gets incremented every time
    a habit object is created. Every Habit is assigned an ID based on this
    counter that lasts for the runtime of the program (**the runtimeID should** 
    ***not*** **be saved in the JSON**). This is used internally to allowe App 
    and Monitor to send copies of Habits to each other while keeping the
    association. That way, if a user makes a change, the change is consistent.
    """
    def __init__(
        self,
        name: str,
        desc: str,
        user: int,
        id: int = -1,
        startDate = 0,
        endDate = 0,
        frequency: dict = None,
        isShared: bool = False,
        streak = None,
        streakLog = [],
        lastLogged = 0,
        goalList = []
    ):
        """constructor for habit object
        if the name is one of the common template; use that  
        Args:
            name (_type_): _description_
            desc (_type_): _description_
            freq (_type_): _description_
            user (_type_): _description_
            startDate (_type_): _description_
            endDate (_type_): _description_
            frequency (_type_): _description_
            isShared (_type_): _description_
            streak (_type_): _description_
            streakLog (_type_): _description_
            lastLogged (_type_): _description_
            goalList (_type_): _description_
        """
        #FIXME: How do I specify that startDate and below are optional in the docstring?

        if id >= 0:
            self.runtimeID = id
        else:
            self.runtimeID = Habit.globalRuntimeCount
            Habit.globalRuntimeCount += 1
        self.habitName = name
        self.description = desc
        self.startDate = startDate
        self.endDate = endDate # Move interactive prompts to a separate function
        self.userID = user # passed in from the user profile of the person who created the habit
        self.frequency = frequency
        self.isShared = isShared
        self.streak = streak
        self.streakLog = streakLog
        self.lastLogged = lastLogged
        self.goalList = goalList

    def create(self):
        self.startDate = datetime.datetime.now()
        self.endDate = self.promptEndDate()
        frequency = freq.Frequency()
        self.frequency = frequency.setFrequency()
        self.isShared = self.setSharedStatus()

    def initializeStreak(self):
        """
        If self.streak is a list (loaded from JSON), convert it into a Streak instance.
        This method creates a new Streak object using the habit's userID, habitName, and frequency.
        It then copies over the streak log and count.
        """
        newStreak = s.Streak(self.userID, self.habitName, self.frequency)
        newStreak.streakLogged = self.streak
        newStreak.streakCount = len(self.streak)
        self.streak = newStreak

    def editHabit(self, existingHabits):

        while True:
            print("============================================================\n")

            print("Habit: " + self.getName())
            print("UserID: " + str(self.getUserId()))
            print("Description: " + self.getDescription() + "\n")
            print(f"End date: {self.getEndDate()}")
            if self.getSharedStatus() == True:
                print("Shared: Yes\n")
            else:
                print("Shared: No\n")

            print("============================================================\n")

        
            print("------------------------------------------------------------\n"
                "  Actions: \n"
                  "1. Change Habit Name\n"
                  "2. Edit description\n"
                  "3. Change end date\n"
                  "4. Change Habit Frequency\n"
                  "5. Change shared setting\n"
                  "6. Back\n"
                  "------------------------------------------------------------\n")
            
            try:
                userInput = int(input("Enter the menu selection "
                    "by entering the cooresponding number: "))
                
                if 1 <= userInput <= 6:
                    match userInput:
                        case 1:
                            self.habitName = isValidHabitName(existingHabits)
                        case 2:
                            self.description = input("Input a new description for the habit:\n")
                        case 3:
                            self.endDate = self.setEndDate()
                        case 4:
                            frequency = freq.Frequency()
                            self.frequency = frequency.setFrequency()
                        case 5:
                            self.isShared = self.setSharedStatus()
                        case 6:
                            return


            except ValueError:
                print("Invalid input. Enter numbers only.")


    def convertHabitToDictionary(self, habit):
        """
        converts habit data to a dictionary for easy data storage
        """
        if habit.streak is not None and isinstance(habit.streak, list):
            habit.initializeStreak()
    
        # Now, for the "streak" field, check if it's a Streak instance or already a dict.
        if habit.streak is not None:
            if hasattr(habit.streak, "convertToDictionary"):
                streakDict = habit.streak.convertToDictionary()
            elif isinstance(habit.streak, dict):
                streakDict = habit.streak
            else:
                streakDict = []
        else:
            streakDict = []
        return{
            "habitName": habit.habitName,
            "description": habit.description,
            "startDate" : self.convertDate(habit.startDate),
            "endDate": habit.convertDate(self.endDate),
            "userID": habit.userID,
            #"frequency":self.frequency,
            #"frequency": self.frequency,
            "frequency":self.frequency,
            "isShared": habit.isShared,
            "streak": streakDict,
            "lastLogged": habit.convertDate(self.lastLogged),
            #FIXME
            "goalList": [goal.to_dict() for goal in habit.goalList]
        }

    def convertStreak(self, streak):
        if streak is None:
            return None
        else:
            return streak.convertToDictionary()

    @classmethod
    def convertFromDictionary(cls, habit_dict):
        """Create Habit object from dictionary"""
        habit = cls(
            habit_dict["habitName"],
            habit_dict["description"],
            habit_dict["userID"]
        )
        habit.startDate = datetime.datetime.fromisoformat(habit_dict["startDate"])
        habit.endDate = datetime.datetime.fromisoformat(habit_dict["endDate"]) if habit_dict["endDate"] else None
        habit.frequency = habit_dict["frequency"]
        habit.isShared = habit_dict["isShared"]
        habit.streak = habit_dict["streak"]
        habit.lastLogged = datetime.datetime.fromisoformat(habit_dict["lastLogged"]) if habit_dict["lastLogged"] else None
        #TODO: implement goal dictionary conversion after making goal
        # habit.goalList = [Goal.convertFromDictionary(goal_dict) for goal_dict in habit_dict["goalList"]]
        habit.goalList = [g.loadGoal(goal_dict) for goal_dict in habit_dict.get("goalList", [])]
        return habit
    


    # We can use datetime.fromisoformat/datetime.isoformat for same purpose
    def convertDate(self, date):
        if(date == 0):
            return 0
        else:
            return date.strftime("%Y-%m-%d %H:%M:%S")

    def promptEndDate(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        validInput = False


        while validInput is False:

            choice = input("Do you want to set an end date for this habit? (Y/N): ")

            if choice.upper() == "Y":
                validInput = True
                return self.setEndDate()
            elif choice.upper() == "N":
                validInput = True
                return 0 
            else:
                print("Invalid input! \n")

    def setEndDate(self):
        """_summary_

        Returns:
            _type_: _description_
        """

        validDate = False

        while validDate == False:

            endDateRaw = input("Input end date for " + self.habitName + " in MM/DD/YYYY format: ")
            endDateParsed = endDateRaw.split("/")

            # this is definitely gonna need some more robust error checking
            # in the future,but I also do not know how I can make it work for
            # every month without checking if for every month the user inputs
            # it has the correct number of days, but right now the way that this
            # is situated you can make fucked up nonsense like February 31st happen.
            # just keep this in mind for the future


            month = int(endDateParsed[0])
            day = int(endDateParsed[1])
            year = int(endDateParsed[2])

            #check if the date is going to work with the MM/DD/YYYY format required

            if(month <= 12 and month >= 1):
                if(day <= 31 and day >= 1):
                    if(year <= 9999 and year >= 2025):
                        #if it gets this far, it works
                        validDate = True
                        break
                    elif year >= 10000:
                        validDate = False
                        #easter egg
                        print("Never thought that this would last long enough for Y10k"
                              "to be a problem, but here we are\n")

            # We should also consider error handling to prevent users from inputting
            # a date in the past because that might cause some issues with the program's
            # logic, but I don't know how to do that right now


            print("Please enter a valid date in MM/DD/YYYY format\n")

        endDate = datetime.datetime(year, month, day)
        return endDate

    def setSharedStatus(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        """Prompts the user to decide whether to share the habit."""
        validInput = False
        while not validInput:
            choice = input("Do you want to share " + self.getName() + " with other users? (Y/N): ").strip().lower()
            if choice == "y":
                validInput = True
                return True
            elif choice == "n":
                validInput = True
                return False
            else:
                print("Invalid input! Please enter Y or N.")

    # simple getter functions
    # All of those functions already existed within the code in lines 64-110

    def viewHabit(self, existingHabits,index):
        """_summary_
        """
        #lets the user view the habit

        print("============================================================\n")

        print("Habit: " + self.getName())
        print("UserID: " + str(self.getUserId()))
        print("Description: " + self.getDescription() + "\n\n")
        print("Start Date: ")
        print(self.getStartDate())
        print("\n")


        print("End date: ")
        print(self.getEndDate())
        print("\n\n")

        if(self.lastLogged != None):
            print(f"Time last logged: {self.lastLogged}")
        else:
            print("Time last logged: Never")
        
        if self.streak is not None:
            if isinstance(self.streak, dict):
                dictVal = self.streak
                newStreak = s.Streak(0, "streak", None)
                newStreak.fromDict(dictVal)
                self.streak = newStreak
            elif isinstance(self.streak, list):
                if len(self.streak) > 0:
                    if isinstance(self.streak[0], dict):
                        newStreak = s.Streak(0, "streak", None)
                        newStreak.fromDict(self.streak[0])
                        self.streak = newStreak
                    else:
                        self.streak = self.streak[0]
                else:
                    print("No streak data available.")
                    #return

            if self.streak is s.Streak:
                streakCount = self.streak.getStreakCount()
                print(f"Current Streak: {streakCount}")
        else:
            print("Current streak: 0")
        
        if self.getSharedStatus() is True:
            print("Shared: Yes\n")
        else:
            print("Shared: No\n")

        print("============================================================\n")

        while True:

            print("------------------------------------------------------------\n"
                " Actions: \n"
                " 1. Log Habit\n"
                " 2. Manage Goals\n"
                " 3. View Streak\n"
                " 4. Edit habit\n"
                " 5. Delete habit\n"
                " 6. Back\n"
                "------------------------------------------------------------\n")
            try:
                userInput = int(input("Enter the menu selection "
                    "by entering the cooresponding number: "))
                
                if 1 <= userInput <= 6:
                    match userInput:
                        case 1:
                            self.logHabit()
                        case 2:
                            self.manageGoals()
                        case 3:
                            self.streak.viewStreak()
                        case 4:
                            #edit habit
                            # Call the current user's habit list
                            self.editHabit(existingHabits)

                        case 5:
                            existingHabits.pop(index)
                            del self
                            return
                        case 6:
                            return
                else: print("Invalid input, please enter a number from 1 to 3\n")

            except ValueError:
                print("Invalid input. Enter numbers only.")
        
        print("test")

    def __eq__(self, other):
        if type(other) is not Habit:
            return False
        else:
            return other.runtimeID == self.runtimeID
        
    # ----------------------------------------------------------- GETTER -----------------------------------------------------------
    
    def getName(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns name
        return self.habitName

    def getDescription(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns description
        return self.description

    def getFrequency(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns frequency
        return self.frequency

    def getStartDate(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns start date
        return self.startDate

    def getEndDate(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns end date
        if self.endDate == 0:
            return "None set!"
        else:
            return self.endDate

    def getUserId(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns user ID
        return self.userID

    def getSharedStatus(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #returns whether or not the habit is shared
        return self.isShared

    # simple getter functions
    # All of those functions already existed within the code in lines 64-110

    def deleteHabit(self):
        """_summary_
        """
        #lets the user delete the habit
        pass

    def shareHabit(self, isShared):
        """_summary_

        Args:
            isShared (bool): _description_
        """
        #toggles whether the habit is shared or not
        self.isShared = isShared
        pass

    def logHabit(self):
        """
        marks the habit as logged and updates the habit's streak
        """
        #get a datetime object of the current time right now
        timeLogged = datetime.datetime.now()
        #mark the habit as logged
        self.lastLogged = timeLogged

        #check if habit has an active streak
        if(self.streak == None):
            #if it doesn't, instantiate a streak object
            self.streak = s.Streak(self.userID, self.habitName, self.frequency)
            self.streak.logStreak(timeLogged)
        
        #if there is already a streak, log it
        else:
            if isinstance(self.streak, list):
                self.initializeStreak()
            self.streak.logStreak(timeLogged)

        #integrate streak
        #self.streak.logStreak(timeLogged)
        #self.streak.heatmap()
        self.lastLogged = timeLogged



    def manageGoals(self):
        """Displays goal management menu."""
        while True:
            print("\n--- Manage Goals ---")
            print("1. View Goals")
            print("2. Add Goal")
            print("3. Edit Goal")
            print("4. Remove Goal")
            print("5. Track Progress")
            print("6. Back")
            
            try:
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    self.viewGoals()
                elif choice == 2:
                    self.addGoal()
                elif choice == 3:
                    self.editGoal()
                elif choice == 4:
                    self.removeGoal()
                elif choice == 5:
                    self.trackGoalProgress()
                elif choice == 6:
                    return
                else:
                    print("Invalid choice. Try again.")
            except ValueError:
                print("Invalid input. Enter a number.")

    def viewGoals(self):
        """Displays all goals for the selected habit."""
        if not self.goalList:
            print("No goals set for this habit.")
            return
        for index, goal in enumerate(self.goalList, start=1):
            print(f"{index}. {goal.goalType} - Target: {goal.target}, Progress: {goal.progress}/{goal.target}")

    def addGoal(self):
        """Adds a new goal to the habit."""
        if len(self.goalList) >= 3:
            print("You can have a maximum of 3 active goals per habit.")
            return
        
        goalType = input("Enter goal type (streak/completion/duration): ")
        target = int(input("Enter goal target: "))
        start_date = datetime.datetime.now()
        streakHolded = True if goalType.lower() == "streak" else False
        newGoal = g.Goal(goalType, target, streakHolded, remindMe=False, start_date=start_date, end_date=None, isActive=True)
        self.goalList.append(newGoal)
        print("Goal added successfully!")
        # TODO FIX THIS!!
        print("Current Goals in Listed are:", [goal.to_dict() for goal in self.goalList])


    def editGoal(self):
        """Allows editing of an existing goal."""
        if not self.goalList:
            print("No goals to edit.")
            return
        
        self.viewGoals()
        try:
            choice = int(input("Select goal to edit: "))
            if 1 <= choice <= len(self.goalList):
                goal = self.goalList[choice - 1]
                print("\nWhat do you want to edit?")
                print("1. Edit Goal Type")
                print("2. Edit Goal Target")
                edit_choice = int(input("Enter your choice: "))
                if edit_choice == 1:
                    new_goal_type = input("Enter new goal type (streak/completion/duration): ").lower().strip()
                    if new_goal_type not in ["streak", "completion", "duration"]:
                        print("Invalid goal type. Please choose from streak, completion, or duration.")
                    else:
                        goal.goalType = new_goal_type
                        goal.streakHolded = True if new_goal_type == "streak" else False
                        print("Goal type updated successfully!")
                elif edit_choice == 2:
                    try:
                        new_target = int(input("Enter new target value: "))
                        goal.target = new_target
                        print("Goal target updated successfully!")
                    except ValueError:
                        print("Invalid input for target. Please enter a number.")
                else:
                    print("Invalid edit option.")
            else:
                print("Invalid goal selection.")
        except ValueError:
            print("Invalid input.")

    def removeGoal(self):
        """Removes a goal from the habit."""
        if not self.goalList:
            print("No goals to remove.")
            return
        
        self.viewGoals()
        try:
            choice = int(input("Select goal to remove: "))
            if 1 <= choice <= len(self.goalList):
                self.goalList.pop(choice - 1)
                print("Goal removed successfully!")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input.")
    
    def trackGoalProgress(self):
        """Tracks and displays progress of all goals in a habit."""
        if not self.goalList:
            print("No goals to track.")
            return
        
        print("\n--- Goal Progress ---")
        for goal in self.goalList:
            print(f"{goal.goalType} - Progress: {goal.progress}/{goal.target}")




    def getExistingHabits(self) -> list:
        existingHabits = []
        userData = self.datamanager.loadFromJSON()
        for user in userData:
            if user["userID"] == self.userID:
                existingHabits = user['habitList']

        return existingHabits


def getTemplates():
    """
    making dictionaries for habit templates
    """

    templates = []

    waterTemplate = {
        "name": "Drink Water",
        "desc": "Make sure to drink water"
    }

    templates.append(waterTemplate)

    exerciseTemplate = {
        "name": "Exercise",
        "desc": "Go to the gym and exercise regularly"
    }

    templates.append(exerciseTemplate)

    sleepTemplate = {
        "name": "Get Sleep",
        "desc": "Make sure to get to sleep on time"
    }

    templates.append(sleepTemplate)

    homeworkTemplate = {
        "name": "Homework",
        "desc": "Make sure to do your homework"
    }

    templates.append(homeworkTemplate)

    return templates

from backend.src.monitor.monitor import cq

def createHabit(userID, existingHabits):
    """
    Helper function for creating habits or using templates
    """

    while True:
        print("------------------------------------\n"
              "| 1. Make New Custom Habit         |\n"
              "| 2. Make Habit from Template      |\n"
              "------------------------------------\n"
              "| 0. Return to User Menu           |\n"
              "------------------------------------\n")

        try:
            userInput = int(input("Enter the menu selection "
                "by entering the cooresponding number: "))

            if 1 <= userInput <=2:
                match userInput:
                    case 1:
                        habitName = isValidHabitName(existingHabits)
                        habitDesc = input("Enter a brief description for your habit:\n")
                        newHabit = Habit(habitName, habitDesc, userID)
                        newHabit.create()
                        cq.setReminder(newHabit)
                        return newHabit
                    case 2:

                        templates = getTemplates()

                        while True:

                            print("------------------------------------\n"
                                  "| Select a template from the list: |\n"
                                  "| 1. Drink Water                   |\n"
                                  "| 2. Exercise regularly            |\n"
                                  "| 3. Go to bed on time             |\n"
                                  "| 4. Get your homework done        |\n"
                                  "------------------------------------\n"
                                  "| 0. Return to User Menu           |\n"
                                  "------------------------------------\n")
                            try:
                                userInput2 = int(input("Enter the menu selection "
                                                "by entering the cooresponding number: "))

                                if userInput2 == 0:
                                    return None

                                if userInput2 <= len(templates):
                                    currentTemplate = templates[userInput2 - 1]

                                    newHabit = Habit(currentTemplate["name"],
                                                     currentTemplate["desc"], userID)
                                    newHabit.create()
                                    cq.setReminder(newHabit)
                                    return newHabit
                                else:
                                    print("Invalid input, please enter a number from 1 to 4\n")
                            except ValueError:
                                print("Invalid input. Enter numbers only.")
            elif userInput == 0:
                return None
            else:
                print("Invalid input, please enter a number from 1 to 2\n")

        except ValueError:
            print("Invalid input. Enter numbers only.")

def isValidHabitName(existingHabits):     # CREATE FILE THAT STORES EXISTING HABITS
        
    invalid = True
    allowedChars = set("ABCABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ")

    while invalid:
        habitName = input("Input a new name for the habit: ")
        duplicate = False


        for item in existingHabits:
            #check the list of the habits and see if there is a duplicate
            if item.habitName == habitName:
                duplicate = True
                break

        if not all (char in allowedChars for char in habitName):
            print("The habit's name can only contain latin letters [A-z] and spaces,"
                "please try again.")

        elif(duplicate == True):
            print("This habit has the same name as another, please input"
            "a different name")
        else:
            invalid = False

    return habitName
            

def loadHabit(habitDict):
    # ASPEN WAS HERE
    habit_name = habitDict.get('habitName', 'Error: missing name')
    habit_desc = habitDict.get('description', 'Error: missing description')
    habit_userID = habitDict.get('userID', -1)
    habit = Habit(habit_name,habit_desc,habit_userID)

    habit.startDate = restoreDateTime(habitDict.get("startDate", "2001-01-01 00:00:00"))
    habit.endDate = restoreDateTime(habitDict.get("endDate", 0))
    habit.frequency = habitDict.get("frequency", "FREQUENCY PLACEHOLDER")
    habit.isShared = habitDict.get("isShared", False)
    habit.streak = habitDict.get("streak", 0)
    habit.lastLogged = restoreDateTime(habitDict.get("lastLogged", 0))

    habit.goalList = habitDict.get("goalList", [])

    habit.goalList = g.restoreGoal(habit.goalList)

    return habit



def restoreDateTime(date_time):

    if date_time is None:
        return 0

    if date_time == 0 or date_time == "0":
        return 0
    else:
        format = "%Y-%m-%d %H:%M:%S"
        datetimeStr = datetime.datetime.strptime(date_time, format)

        return datetimeStr

# main function exists here for testing purposes


def main():
    #just some data to test the creating habit function


    #placeholder, I know Aspen is working on this function,
    # and I will integrate it once i have their code
    # frequency = 'H'
    # userID = 696969

    # #placeholder, I know Aspen is working on this function,
    # # and I will integrate it once i have their code
    # # frequency2 = 'D'

    # print("Testing Habit Creation\n")
    # testHabit = createHabit(userID)

    # print("Testing Habit Viewing\n")
    # testHabit.viewHabit()

    # print("Testing Editing Habits\n")
    # testHabit.editHabit(name2, description2)

    # print("Testing viewing the edited habit\n")
    # testHabit.viewHabit()

    # print("Testing the Set Frequency\n")
    # testHabit.frequency.setFrequency()

    # testHabit.getFrequency()
    # print("Test over\n")
    testHab = Habit("test","test",0)
    testEndate = testHab.setEndDate()

    pass

if __name__ == "__main__":
    main()
