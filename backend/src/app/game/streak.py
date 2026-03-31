"""
Suggested edits: Aspen Frazee
Author(s): Natalia Zaitseva
Date: 2/3/2025
Description: Streak Class for the Habit Tracker App.
            Interacts with the Goal class to track and set streaks, which is also
            interacts with Habit class because Goal inherits from the Habit.
            Interacts with the Achievements class to let it to unlock achievements.
"""
#streak.py - Kitab
# Establishes backend/ as the root folder
import sys
import os
import json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *
from backend.src.app.profile import profile

from datetime import datetime, timedelta, date
import matplotlib.pyplot as plt
import calendar


if sys.platform == "win32":
    from backend.pkgs.termcolor import termcolor as tc
else:
    import termcolor as tc



class Streak:
    """_summary_
    """
    _DEFAULT_DATABASE = os.path.join(backend_data, "streak.json")

    def __init__(self, userID, streakName,frequency):
        """constructor for streak object

        Args:
            streakName (_type_): _description_
            lastCompletedDate (_type_): _description_
        """
        self.userID = userID
        self.streakName = streakName
        self.startDate = datetime.now()
        self.streakLastLogged = None
        self.streakFrequency = frequency
        self.streakCount = 0
        self.currentStreak = True
        self.hasMiss = False
        self.status = "Logged"
        self.pastStreaks = [] #store all past streaks in a list of dictonaries
        self.streakLogged = []


    def viewStreak(self):
        """
        fucntion to view streak for the user
        """
        print("-------------------------------------------------\n")
        print("|      Choose an option to view your streak:     |\n")
        print("-------------------------------------------------\n")
        print("|           1. Heatmap                           |\n"
              "|           2. Weekly Graph                      |\n"
              "|           3. Monthly Graph                     |\n"
              "-------------------------------------------------\n")
        try:
                userInput = int(input("Enter the menu selection "
                    "by entering the cooresponding number: "))

                if 1 <= userInput <= 3:
                    match userInput:
                        case 1:
                            self.heatmap()
                        case 2:
                            self.weeklyProgressGraph()
                        case 3:
                            self.monthlyProgressGraph()
                else:
                    print("Invalid input, please enter a number from 1 to 3\n")
        except ValueError:
            print("Invalid input. Enter numbers only.")

    def logStreak(self, timeLogged, in_no_log = False):
        """
        gets data from the corresponding function in the streak's habit and 
        """
        now = datetime.now()
        self.streakLastLogged = timeLogged
        reminders = self.streakFrequency["Type"]
        if reminders == 1:
            self.updateDailyStreak(now, timeLogged, in_no_log)
        elif reminders == 2:
            self.updateWeeklyStreak(now, timeLogged, in_no_log)
        elif reminders == 3:
            self.updateMonthlyStreak(now, timeLogged, in_no_log)

    def updateDailyStreak(self, currentTime, timeLogged, no_log = False):
        """
        Checks if today's daily reminders have been logged.
        For each daily reminder time in self.streakFrequency["Daily"],
        if currentTime is at least 30 minutes after the scheduled reminder time
        and no 'logged' entry exists for today, mark the streak as missed.
        """

        today = currentTime.date()
        dailyReminders = self.streakFrequency.get("Daily", [])
        if not dailyReminders:
            print("No daily reminders set.")
            return
        if not isinstance(dailyReminders, list):
            dailyReminders = [dailyReminders]

        validLogging = False
        for reminder in dailyReminders:
            try:
                #convert the reminder to a time object
                reminderTime = datetime.strptime(reminder, "%H:%M").time() if isinstance(reminder, str) else reminder
            except Exception as e:
                print(f"Error parsing reminder time {reminder}: {e}")
                continue
            
            scheduledDt = datetime.combine(today, reminderTime)
            windowEnd = scheduledDt + timedelta(minutes=30)
            print(f"Checking window: {scheduledDt.strftime('%H:%M')} to {windowEnd.strftime('%H:%M')}")
            
            #check if currentTime falls within the 30 mins window
            if currentTime < windowEnd:
                validLogging = True
                break

        if not validLogging:
            print("Time window has passed and no valid log can be made for today. Marking as missed.")
            now = datetime.now()
            self.streakCount = 0
            self.hasMiss = True
            self.streakLogged.append({'date': now.strftime("%Y-%m-%d %H:%M:%S"), 'status': 'missed'})
            return
        
        if no_log:
            return

        #check if habit was already logged today
        loggedToday = any(
            (
                datetime.strptime(entry.get("date"), "%Y-%m-%d %H:%M:%S").date()
                if isinstance(entry.get("date"), str)
                else entry.get("date")
            ) == today and entry.get("status") == "logged"
            for entry in self.streakLogged if entry.get("date") is not None
        )
        
        if loggedToday:
            print("Habit already logged today. No update made.")
            return

        self.streakCount += 1
        self.streakLogged.append({'date': timeLogged.strftime("%Y-%m-%d %H:%M:%S"), 'status': 'logged'})
        print(f"Habit logged at {timeLogged}")
        print(self.streakLogged)
                    
    def updateWeeklyStreak(self, currentTime, timeLogged, no_log = False):
        today = currentTime.date()
    
        weeklyReminders = self.streakFrequency.get("Weekly", [])
        if not weeklyReminders:
            print("No weekly reminders set.")
            return
        if not isinstance(weeklyReminders, list):
            weeklyReminders = [weeklyReminders]
        
        #check if today's weekday is scheduled for this weekly habit
        today_weekday = today.strftime("%A")
        if today_weekday not in weeklyReminders:
            print(f"Today ({today_weekday}) is not a scheduled weekly day for this habit. No update made.")
            return

        #get the daily reminder times (which define the allowed logging window)
        dailyReminders = self.streakFrequency.get("Daily", [])
        if not dailyReminders:
            print("No daily reminder times set for this habit.")
            return
        if not isinstance(dailyReminders, list):
            dailyReminders = [dailyReminders]
        
        validLogging = False
        for reminder in dailyReminders:
            try:
                reminderTime = datetime.strptime(reminder, "%H:%M").time() if isinstance(reminder, str) else reminder
            except Exception as e:
                print(f"Error parsing reminder time {reminder}: {e}")
                continue
            
            scheduledDt = datetime.combine(today, reminderTime)
            windowEnd = scheduledDt + timedelta(minutes=30)
            print(f"Checking window: {scheduledDt.strftime('%H:%M')} to {windowEnd.strftime('%H:%M')}")
            
            if currentTime < windowEnd:
                validLogging = True
                break

        if not validLogging:
            print("Time window has passed and no valid log can be made for today. Marking as missed.")
            now = datetime.now()
            self.streakCount = 0
            self.hasMiss = True
            self.streakLogged.append({'date': now.strftime("%Y-%m-%d %H:%M:%S"), 'status': 'missed'})
            return
        
        if no_log:
            return

        loggedToday = any(
            (
                datetime.strptime(entry.get("date"), "%Y-%m-%d %H:%M:%S").date()
                if isinstance(entry.get("date"), str)
                else entry.get("date")
            ) == today and entry.get("status") == "logged"
            for entry in self.streakLogged if entry.get("date") is not None
        )
        
        if loggedToday:
            print("Habit already logged today. No update made.")
            return
        else:
            self.streakCount += 1
            self.streakLogged.append({'date': timeLogged.strftime("%Y-%m-%d %H:%M:%S"), 'status': 'logged'})
            print(f"Habit logged at {timeLogged}")
            print(self.streakLogged)


    def updateMonthlyStreak(self, currentTime, timeLogged, no_log = False):
        today = currentTime.date()
    
        monthlyReminders = self.streakFrequency.get("Monthly", [])
        if not monthlyReminders:
            print("No monthly reminders set.")
            return
        if not isinstance(monthlyReminders, list):
            monthlyReminders = [monthlyReminders]
        
        #check if today is one of the scheduled monthly days
        if today.day not in monthlyReminders:
            print(f"Today ({today.day}) is not a scheduled monthly day for this habit. No update made.")
            return

        dailyReminders = self.streakFrequency.get("Daily", [])
        if not dailyReminders:
            print("No daily reminder times set for this habit.")
            return
        if not isinstance(dailyReminders, list):
            dailyReminders = [dailyReminders]
        
        validLogging = False
        for reminder in dailyReminders:
            try:
                reminderTime = datetime.strptime(reminder, "%H:%M").time() if isinstance(reminder, str) else reminder
            except Exception as e:
                print(f"Error parsing reminder time {reminder}: {e}")
                continue
            
            scheduledDt = datetime.combine(today, reminderTime)
            windowEnd = scheduledDt + timedelta(minutes=30)
            print(f"Checking window: {scheduledDt.strftime('%H:%M')} to {windowEnd.strftime('%H:%M')}")
            
            if currentTime < windowEnd:
                validLogging = True
                break

        if not validLogging:
            print("Time window has passed and no valid log can be made for today. Marking as missed.")
            now = datetime.now()
            self.streakCount = 0
            self.hasMiss = True
            self.streakLogged.append({'date': now.strftime("%Y-%m-%d %H:%M:%S"), 'status': 'missed'})
            return

        if no_log:
            return
        
        loggedToday = any(
            (
                datetime.strptime(entry.get("date"), "%Y-%m-%d %H:%M:%S").date()
                if isinstance(entry.get("date"), str) else entry.get("date")
            ) == today and entry.get("status") == "logged"
            for entry in self.streakLogged if entry.get("date") is not None
        )
        
        if loggedToday:
            print("Habit already logged today. No update made.")
            return
        else:
            self.streakCount += 1
            self.streakLogged.append({'date': timeLogged.strftime("%Y-%m-%d %H:%M:%S"), 'status': 'logged'})
            print(f"Habit logged at {timeLogged}")
            print(self.streakLogged)


    def checkTimeLogged(self, timeLogged):

        #this logic checks if the streak is daily
        if(self.streakFrequency["Monthly"] is None and self.streakFrequency["Weekly"] is None):
            #if this is true, the streak is daily
            #there are a maximum of three reminder times in a day

            reminderTimes = [] #make a list of reminder times

            #check all of the items under the "daily" key and add them to the list if they are a time
            for reminder in self.streakFrequency["Daily"]:
                if isinstance(reminder, datetime.time):
                    reminderTimes.append(reminder)
                    print(f"(TEST) Time: {reminder.strftime('%H:%M')}")
                    #testing has demonstrated this logic works

            #first off, check if the time that the streak has been logged is less than 24 hours from the previous time
            oneDayAgo = timeLogged - timedelta(days=1)
            print(str(oneDayAgo))

            if((int(oneDayAgo.day)-int(self.streakLastLogged.day))>1):
                print("TEST: Streak last logged over a day ago")
            else:
                print("TEST: Streak last logged within the last day")

            #testing datetime.timedelta



            for reminder in reminderTimes:

                thirtyMinFromNow = timeLogged + timedelta(minutes=30)
                print(str(thirtyMinFromNow))

                thirtyMinAgo = timeLogged - timedelta(minutes=30)
                print(str(thirtyMinAgo))

            pass
        #this logic checks if the string is weekly
        elif(self.streakFrequency["Monthly"] is None):
            pass
        #if the string is neither weekly nor daily, it is monthly
        else:
            pass


    def getStreakCount(self):
        #returns the current count of the streak
        return self.streakCount
    
    def getFrequency(self):
        return self.streakFrequency


    def weeklyProgressGraph(self):
        """
        function to display weekly progress graph based on the completed or missed streak
        during that period of time
        """
        today = datetime.today().date()
        startWeek = today - timedelta(days=today.weekday())
        
        weekDates = [startWeek + timedelta(days=i) for i in range(7)]
        
        statusValue = {
            "logged": 2,
            "missed": 1
        }
        
        colorMap = {
            2: 'green',  
            1: 'red',   
            0: 'grey'   
        }
        
        statuses = []
        for d in weekDates:
            expectedDate = d.strftime('%Y-%m-%d')
            matchingEntries = [
                entry for entry in self.streakLogged 
                if entry.get("date") and entry.get("date").startswith(expectedDate)
            ]
            if matchingEntries:
                entry = matchingEntries[0]
                value = statusValue.get(entry.get("status"), 0)
            else:
                value = 0
            statuses.append(value)
   
        dayLabels = [d.strftime('%a') for d in weekDates]
        xPositions = list(range(len(weekDates)))
        
        barColors = [colorMap[v] for v in statuses]
        
        plt.figure(figsize=(8, 4))
        plt.bar(xPositions, statuses, color=barColors)
        plt.xlabel('Day of Week')
        plt.ylabel('Status')
        plt.title('Weekly Progress Graph')
        plt.xticks(xPositions, dayLabels)
        plt.yticks([0, 1, 2], ['Empty', 'Missed', 'Logged In'])
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()
            

    def monthlyProgressGraph(self):
        """
        function to display monthly progress graph based on the completed or missed streak
        during that period of time
        """

        month = self.startDate.month
        year = self.startDate.year
        
        #determine the number of days in the month
        numDays = calendar.monthrange(year, month)[1]
        days = list(range(1, numDays + 1))

        #convert streakLog into booleans array
        statuses = [1 if entry.get("status") == "logged" else 0 for entry in self.streakLogged]

        status_value = {
            "logged": 2,
            "missed": 1
        }

        color_map = {
            2: 'green',
            1: 'red',
            0: 'grey'
        }

        statuses = []
        for day in days:
            expectedDate = date(year, month, day).strftime('%Y-%m-%d')
            matching_entries = [
                entry for entry in self.streakLogged 
                if entry.get("date") and entry.get("date").startswith(expectedDate)
            ]
            if matching_entries:
                entry = matching_entries[0]
                value = status_value.get(entry.get("status"), 0)
            else:
                value = 0
            statuses.append(value)
        bar_colors = [color_map[v] for v in statuses]
        
        plt.figure(figsize=(10, 4))
        plt.bar(days, statuses, color=bar_colors)
        plt.xlabel('Day')
        plt.ylabel('Status')
        plt.title('Monthly Progress Graph')
        plt.yticks([0, 1, 2], ['Empty', 'Missed', 'Logged In'])
        plt.xticks(days) 
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()
            

    def heatmap(self):
        """
        function to identify habit patterns by using heatmap
        """
        print("")

        firstDayIndex = (self.startDate.replace(day=1).weekday() + 1) % 7

        #get the month length
        logInDate = datetime.today().strftime('%d')
        month = self.startDate.month
        year = self.startDate.year
        monthLengths = [
            31, 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31
        ]
        numDays = monthLengths[month - 1]

            
        daysHeader = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
        print(" ".join(daysHeader))
        row = ["  "] * firstDayIndex
        
        for day in range(1, numDays + 1):
            expectedDateStr = date(year, month, day).strftime('%Y-%m-%d')
            expectedDateObj = datetime.strptime(expectedDateStr, "%Y-%m-%d").date()

            matchingEntries = []
            for entry in self.streakLogged:
                entryDate = entry.get("date")
                if entryDate:
                    if isinstance(entryDate, str):
                        if entryDate.startswith(expectedDateStr):
                            matchingEntries.append(entry)
                    elif isinstance(entryDate, date):
                        if entryDate == expectedDateObj:
                            matchingEntries.append(entry)
            
            if matchingEntries:
                entry = matchingEntries[0]
                if entry.get("status") == "logged":
                    tile = tc.colored("  ", "red", attrs=["reverse"])
                elif entry.get("status") == "missed":
                    tile = tc.colored("  ", "white", attrs=["reverse"])
                else:
                    tile = tc.colored("  ", "grey", attrs=["reverse"])
            else:
                tile = tc.colored("  ", "grey", attrs=["reverse"])

            row.append(tile)
            
            if len(row) == 7:
                print("  ".join(row))
                print(" ")
                row = []
        
        if row:
            print("  ".join(row))

    def convertToDictionary(self):
        return{
            "userID": self.userID,
            "streakName": self.streakName,
            "streakStartDate": self.convertDate(self.startDate),
            "streakLastLogged": self.convertDate(self.streakLastLogged),
            "streakFrequency":self.streakFrequency,
            "streakCount":self.streakCount,
            "streakStatus": self.status,
            "streakLog":[
            {"date": self.convertDate(entry["date"]) if entry.get("date") not in [None, 0] else 0, 
             "status": entry.get("status", "")}
            for entry in self.streakLogged
        ]
        }
        #userProfile = Profile(userID="12345") use that to call that function

    def convertDate(self, date):
        if date is None or date == 0:
            return 0
        elif isinstance(date, str):
            return date
        else:
            return date.strftime("%Y-%m-%d %H:%M:%S")

    def fromDict(self, streak_dict):
        #TODO use .get() for database validation!
        self.userID = streak_dict["userID"]
        self.streakName = streak_dict["streakName"]
        self.streakFrequency = streak_dict["streakFrequency"]
        self.startDate = datetime.strptime(streak_dict["streakStartDate"], "%Y-%m-%d %H:%M:%S")
        # ASPEN WAS HERE
        # self.streakLastLogged = datetime.strptime(streak_dict["streakLastLogged"], "%Y-%m-%d %H:%M:%S")
        self.streakCount = streak_dict["streakCount"]
        self.status = streak_dict["streakStatus"]
        self.streakLogged = streak_dict.get("streakLog", [])
        


def main():

    frequency = {
        "Daily": [datetime.time(9, 0), datetime.time(17, 0)],
        "Weekly": None,
        "Monthly": None
    }
    
    # Create an instance of Streak.
    my_streak = Streak(userID="12345", streakName="TestStreak", frequency=frequency)
    
    # Test a few methods:
    # For example, log a streak with the current time.
    now = datetime.datetime.now()
    my_streak.logStreak(now)
    
    # Then display the weekly progress graph.
    my_streak.weeklyProgressGraph()

if __name__ == "__main__":
    main()
