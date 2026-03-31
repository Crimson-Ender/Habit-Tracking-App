#frequency.py = Kitab
"""
Original Author: Aspen Frazee
Adapted by: Max Baker, Ethan Jones

Description: A class that handles setting frequency for a habit;  
Notification utilizes the frequency object for habit reminders and  
Streak uses it to keep count of the user's streak.  

Last edited: March 14, 2025

"""
# Establishes backend/ as the root folder
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))
from backend.config import *

import datetime

class Frequency:
    """
    'frequency' is a dictionary containing all of the information about the reminder frequency
    for a habit
    """

 # Functions for setFrequency functionality. Brace yourself.

    def __init__(self):
        """constructor for the frequency object
        if the name is one fo the common template; use that
        Args:
            freq (dict): 1. Type: determines if the object is a default frequency value,  
            a daily reminder, a weekly reminder, or a monthly reminder.  
            2. Daily: a list of datetime.time STRINGS that determines what time  
            of day the reminder notification is sent.  
            3. Weekly: days of the week at strings.  
            4. Monthly: days of the month as integers. 0 is the last day of the month. 
        """
        self.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "",
        }

    # --------------------------- PRIVATE FUNCTIONS --------------------------------------

    def __validateTime(self, time, selectedTimes: list) -> list:
        """Validates the user's time input.  
        Helper funtion for __selectHourly()  

        Args:
            time (str): times the user have inputed for frequency  
            selectedTimes (set): empty set to be filled with user's time inputs  

        Returns:
            selectedTimes (list): A list of datetime.time STRINGS entered by the user and validated.
        """
        try:
            time = int(time)

            if 0 <= time < 2400:
                hour, minute = self.__convertTime(time)
                selectedTimes.append(datetime.time(hour, minute).strftime("%H:%M"))
            else:
                print(f"⚠ Invalid time: {time}. Please enter a time between 0000 and 2359.")

        except ValueError:
            print(f"⚠ Invalid input: {time}. Please enter numbers in military format.")

        return selectedTimes

    def __convertTime(self, time: int) -> int:
        """Helper Function for converting Military time to datetime.time strings

        Args:
            time (int): user inputer time in military time  

        Returns:
            int, int: returns simplified values for hour and minute of the user's inputed time.  
        """

        hour = time // 100
        minute = time % 100
        if hour == 24:
            hour, minute = 0, 0

        return hour, minute

    def __handleTooManyTimes(self, selectedTimes: list) -> list:
        """Validated if the user has selected too many times.  
        Helper funtion for __selectHourly()  

        Args:
            selectedTimes (list): list of datetime.time strings for the user's reminder times.  

        Returns:
            selectTimes (list): selectTimes with the correct amount of items.  
        """

        print("⚠ You have selected too many times.")
        print("Your selected times:", ', '.join(t for t in selectedTimes))

        removeTimes = self.__getTimesToRemove(selectedTimes)

        if removeTimes:
            confirm = input(f"Are you sure you want to remove "
                            f"{', '.join(t for t in removeTimes)}?"
                            "(Y/N): ").strip().upper()

            if confirm == "Y":
                # Keep items in selectedTimes only if it is not in the removeTimes list.
                selectedTimes = [item for item in selectedTimes if item not in removeTimes]
            else:
                print("No times were removed")

        return selectedTimes

    def __getTimesToRemove(self, selectedTimes: list) -> list:
        """Takes in the user's set of times with too many entries  
        and removes the selected items.  
        Max amount of times is 3.  
        Helper funtion for __selectHourly()  

        Args:
            selectedTimes (list): datetime.time strings with too many entries.  

        Returns:
            removeTimes (list): a list of times for removal.
        """

        removeTimes = []

        timeInput = input("\nEnter the time(s) in military time "
                          "to remove separated by a space: ").split()

        for time in timeInput:

            try:
                time = int(time)
                if 0 <= time < 2400:
                    hour, minute = self.__convertTime(time)
                    timeObj = datetime.time(hour, minute).strftime("%H:%M")

                    if timeObj in selectedTimes:
                        removeTimes.append(timeObj)
                    else:
                        print(f"⚠ {timeObj} is not in the selected times.")

                else:
                    print(f"⚠ Invalid time: {time}. Please enter a time between 0000 and 2359.")

            except ValueError:
                print(f"⚠ Invalid input: {time}. Please enter numbers in military format.")

        return removeTimes

    def __handleTooManyWeekDays(self, selectedDays: list) -> list:
        """Validated if the user has selected too many week days.  
        Helper funtion for __selectHourly()  

        Args:
            selectedDays (list): list of strings of the user's reminder days.  

        Returns:
            selectDays (list): selectTimes with the correct amount of items.  
        """

        weeklyDays = {
            "1": "Monday",
            "2": "Tuesday",
            "3": "Wednesday",
            "4": "Thursday",
            "5": "Friday",
            "6": "Saturday",
            "7": "Sunday"
        }

        while len(selectedDays) > 3:

            print("⚠ You have selected too many week days.")
            print("Your selected days:", ", ".join(selectedDays))

            try:

                timeChoice = input("\nEnter the week day(s) to remove "
                                    "separated by a space: ").split()
                # Validate and select days for removal
                removeDays = [weeklyDays[day] for day in timeChoice if
                                day in weeklyDays and weeklyDays[day] in selectedDays]

                if not removeDays:
                    print("⚠ No valid week days selected for removal. Try again.")
                    continue

                confirm = input(f"Are you sure you want to remove "
                                f"{', '.join(removeDays)}? (Y/N): ").strip().upper()

                if confirm == 'Y':
                    selectedDays = [item for item in selectedDays if item not in removeDays]
                else:
                    print("No week days were removed.")

            except ValueError:
                print("⚠ Invalid input. Please enter valid week day numbers.")

        return selectedDays

    def __handleTooManyDays(self, selectedDays: list) -> list:
        """Validated if the user has selected too many days.  
        Helper funtion for __selectHourly()  

        Args:
            selectedDays (list): list of integers for the user's reminder days.  
            0 represents the last day of the month.  

        Returns:
            selectDays (list): selectTimes with the correct amount of items.  
        """
        while len(selectedDays) > 3:

            print("⚠ You have selected too many days.")
            print("Selected days:", ", ".join(map(str, selectedDays)))

            try:

                timeChoice = input("\nEnter the day(s) to remove "
                                    "separated by a space: ").split()
                # Validate and select days for removal
                removeDays = [int(day) for day in timeChoice if
                                      day.isdigit() and int(day) in selectedDays]

                if not removeDays:
                    print("⚠ No valid days selected for removal. Try again.")
                    continue

                confirm = input(f"Are you sure you want to remove "
                                f"{', '.join(map(str, removeDays))}? (Y/N): ").strip().upper()

                if confirm == 'Y':
                    selectedDays = [item for item in selectedDays if item not in removeDays]
                else:
                    print("No days were removed.")

            except ValueError:
                print("⚠ Invalid input. Please enter valid day numbers.")

        return selectedDays

    def __selectOneTime(self) -> list:
        """User enters reminder times in military time.  
        Takes in integers from the range 0,2359 inclusive.  
        Ensures the user cannot enter more than 3 entries.  
        Helper funtion for setFrequency()  

        Returns:
            list: returns a list of datetime.time strings of the user's selected reminder times.
        """
        selectedTimes = []

        while True:
            # User input validation loop.
            timeInput = input("Enter the time for your hourly habit reminder "
                            "in military time as an integer. You may only select one time. "
                            "(EX. 1530 for 3:30 PM): ").split()
            # Checks for valid input.
            updatedTimes = []

            for time in timeInput:
                updatedTimes = self.__validateTime(time, updatedTimes)

            if not updatedTimes:
                print("⚠ No valid times entered. Please try again.")
                continue

            selectedTimes.extend(updatedTimes)

            # Checks if the user inputted too many times.
            while len(selectedTimes) > 1:
                print("You may only select one time.")
                selectedTimes =  self.__handleMoreThanOneTime(selectedTimes)

            if selectedTimes:
                break
            print("⚠ Please enter at least one valid time.")


        return selectedTimes

    def __handleMoreThanOneTime(self, selectedTimes: list) -> list:
        """Validated if the user has selected too many times.  
        Helper funtion for __selectHourly()  

        Args:
            selectedTimes (set): set of datetime.time strings for the user's reminder times.  

        Returns:
            selectTimes (set): selectTimes with the correct amount of items.  
        """

        print("⚠ You have selected too many times.")
        print("Your selected times:", ', '.join(t for t in selectedTimes))

        removeTimes = self.__getTimesToRemove(selectedTimes)

        if removeTimes:
            confirm = input(f"Are you sure you want to remove "
                            f"{', '.join(t for t in removeTimes)}?"
                            "(Y/N): ").strip().upper()

            if confirm == "Y":
                selectedTimes = [item for item in selectedTimes if item not in removeTimes]
            else:
                print("No times were removed")

        return selectedTimes

    def __addReminderTime(self):
        """Adds a reminder time to weekly or monthly reminders.  
        """
        while True:
            try:
                choice = input("Do you want to select a reminder time? (Y/N): ").strip().upper()
                if choice == 'Y':
                    self.frequency['Daily'] =  self.__selectOneTime()
                    return
                elif choice == 'N':
                    print("Reminder time set to default: 1200 ")
                    self.frequency['Daily'] = datetime.time(12,0).strftime("%H:%M")
                    return
                else:
                    print("Invalid input. Please enter Y/N.")
            except ValueError:
                print("Invalid input. Please enter Y or N.")

    def __validateDaily(self):
        """If the user selects to add more than one reminder time,  
        and they have items in the 'Weekly' or 'Monthly' fields,  
        they need to void those selections to create a daily habit.
        """
        try:
            if self.frequency['Weekly'] != "":
                print("WARNING: You have already selected 'Weekly' as your reminder type.")
                print("If you proceed, the times you selected will be deleted.")
                choice = input("Do you wish to proceed? (Y/N): ").strip().upper()

                if choice == 'Y':
                    self.frequency['Weekly'] = ""
                elif choice == 'N':
                    print("Returning to menu.")
                    return None
                else:
                    print("Invalid input. Please enter Y/N.")

            elif self.frequency['Monthly'] != "":
                print("WARNING: You have already selected 'Monthly' as your reminder type.")
                print("If you proceed, the times you selected will be deleted.")
                choice = input("Do you wish to proceed? (Y/N): ").strip().upper()

                if choice == 'Y':
                    self.frequency['Monthly'] = ""
                elif choice == 'N':
                    print("Returning to menu.")
                    return None
                else:
                    print("Invalid input. Please enter Y/N.")

        except ValueError:
            print("Invalid input. Please enter Y or N.")
        return True


    def __validateWeekly(self):
        """If the user has more than one reminder time in 'Daily' or  
        days in 'Monthly', clear the entires to select a monthly reminder.
        """
        try:
            if isinstance(self.frequency['Daily'], list) and len(self.frequency['Daily']) > 1:
                print("WARNING: You have already selected 'Daily' as your reminder type.")
                print("If you proceed, the times you selected will be deleted.")
                choice = input("Do you wish to proceed? (Y/N): ").upper()

                if choice == 'Y':
                    self.frequency['Daily'] = datetime.time(12,0).strftime("%H:%M")
                elif choice == 'N':
                    print("Returning to menu.")
                    return None
                else:
                    print("Invalid input. Please enter Y/N.")

            elif self.frequency['Monthly'] != "":
                print("WARNING: You have already selected 'Monthly' as your reminder type.")
                print("If you proceed, the days you selected will be deleted.")
                choice = input("Do you wish to proceed? (Y/N): ").upper()

                if choice == 'Y':
                    self.frequency['Monthly'] = ""
                elif choice == 'N':
                    print("Returning to menu.")
                    return False
                else:
                    print("Invalid input. Please enter Y/N.")

        except ValueError:
            print("Invalid input. Please enter Y or N.")
        return True


    def __validateMonthly(self):
        """If the user has more than one reminder time in 'Daily' or  
        week days in 'Weekly', clear the entires to select a monthly reminder.
        """
        try:
            if isinstance(self.frequency['Daily'], list) and len(self.frequency['Daily']) > 1:
                print("WARNING: You have already selected 'Daily' as your reminder type.")
                print("If you proceed, the times you selected will be deleted.")
                choice = input("Do you wish to proceed? (Y/N): ").upper()

                if choice == 'Y':
                    self.frequency['Daily'] = datetime.time(12,0).strftime("%H:%M")
                elif choice == 'N':
                    print("Returning to menu.")
                    return None
                else:
                    print("Invalid input. Please enter Y/N.")

            elif self.frequency['Weekly'] != "":
                print("WARNING: You have already selected 'Weekly' as your reminder type.")
                print("If you proceed, the days you selected will be deleted.")
                choice = input("Do you wish to proceed? (Y/N): ").upper()

                if choice == 'Y':
                    self.frequency['Weekly'] = ""
                elif choice == 'N':
                    print("Returning to menu.")
                    return None
                else:
                    print("Invalid input. Please enter Y/N.")

        except ValueError:
            print("Invalid input. Please enter Y or N.")
        return True


    def __selectHourly(self):
        """User enters reminder times in military time.  
        Takes in integers from the range 0,2359 inclusive.  
        Ensures the user cannot enter more than 3 entries.  
        Helper funtion for setFrequency()  

        Returns:
            list: returns a list of datetime.time strings of the user's selected reminder times.
        """

        selectedTimes = []

        while True:
            # User input validation loop.
            timeInput = input("Enter the time for your hourly habit reminder "
                            "in military time as integers, separated by spaces. "
                            "(EX. 1530 for 3:30 PM): ").split()
            # Checks for valid input.
            updatedTimes = []

            for time in timeInput:
                updatedTimes = self.__validateTime(time, updatedTimes)

            if updatedTimes:
                selectedTimes.extend(updatedTimes)

            # Checks if the user inputted too many times.
            while len(selectedTimes) > 3:
                selectedTimes =  self.__handleTooManyTimes(selectedTimes)

            if selectedTimes:
                break
            print("⚠ Please enter at least one valid time.")


        return selectedTimes

    def __selectWeekly(self):
        """Allows the user to select 3 weekdays for their reminders.  
        Helper function for setFrequency().  

        Returns:
            selectedDays (list): a list of strs with selected days.
        """

        weeklyDays = {
            "1": "Monday",
            "2": "Tuesday",
            "3": "Wednesday",
            "4": "Thursday",
            "5": "Friday",
            "6": "Saturday",
            "7": "Sunday"
        }

        selectedDays = []

        print("\nEnter the integer number for the days of the week you "
            "want the reminder on, separated by a space: ")

        for key, day in weeklyDays.items():
            print(f"{key}: {day}")

        while True:

            dayInput = input("Enter the numbers corresponding to the days "
                             "(e.g., 1 3 for Monday & Wednesday): ").split()

            # Validate input and convert to day names
            selectedDays = [weeklyDays[day] for day in dayInput if day in weeklyDays]

            if not selectedDays:
                print("⚠ Invalid input. Please select at least one valid day.")
                continue

            if len(selectedDays) > 3:
                selectedDays = self.__handleTooManyWeekDays(selectedDays)

            # If at least one valid day is selected, exit loop
            if selectedDays:
                break
            print("⚠ Please select at least one valid day.")


        return selectedDays

    def __selectMonthly(self):
        """Allows the user to select 3 days of the month for their reminders.  
        Entry '0' refers to the last day of a month.  
        Helper function for setFrequency().  

        Returns:
            selectedDays (list): returns a list of ints for days of the month.
        """

        selectedDays = []

        while True:

            try:

                dayInput = input("Enter the the days for your monthly reminders, "
                                 "sperated by spaces (EX: 1 15 25) "
                                 "or 0 for the last day of the month: ").split()

                        # Clear the list before adding new inputs
                tempDays = []

                for day in dayInput:
                    day = day.strip()  # Remove any leading/trailing spaces
                    if day.isdigit():
                        dayInt = int(day)
                        if 0 <= dayInt <= 31:
                            tempDays.append(dayInt)
                        else:
                            print(f"⚠ Invalid day: {day}. Please enter a number between 0 and 31.")
                    else:
                        print("⚠ Invalid input. Please enter only numbers.")

                # Update the selectedDays list with valid days
                selectedDays = tempDays

                # Enforce the limit of 3 days
                if len(selectedDays) > 3:
                    selectedDays = self.__handleTooManyDays(selectedDays)

                if selectedDays:
                    break
            except ValueError:
                print("Invalid input. Enter numbers only.")


        return selectedDays

    # --------------------------- PUBLIC FUNCTIONS --------------------------------------

    def setFrequency(self) -> dict:
        """User selects times, weekdays, or days of the month to set reminders for.  
        User can set 1-3 reminders within the day.  
        User can set either 1-3 reminders within the week or  
        1-3 reminders a month.

        Returns:
            self.frequency (dict): "Type": determines if the reminder type is default,  
                                    daily, weekly, or monthly schedule.  
                                   "Daily" autosets to 1200. If user fails to select a time,  
                                   the reminder is auto set for noon.
                                   If times are selected, 
                                   the key value is a list of datetime.time strings.  
                                   "Weekly" autoset as empty string.
                                   If days are selected, key value is a list of str 
                                   days of the week.  
                                   "Monthly" auto set as empty string.  
                                   If days are selected, a key value is a list of ints 
                                   for the days of the month.
        """

        while True:
            print("\nCreate daily, weekly, OR monthly reminders.")
            print("\nYou can create up to 3 reminders for your habit.")
            print("-------------------------\n"
                "|   1. Daily Reminder   |\n"
                "|   2. Weekly Reminder  |\n"
                "|   3. Monthly Reminder |\n"
                "|   4. Accept Reminder  |\n"
                "-------------------------\n")
            try:

                userInput = int(input("Enter the menu selection "
                                      "by entering the cooresponding number: "))

                if 1 <= userInput <= 4:
                    match userInput:

                        # DAILY
                        case 1:

                            self.__validateDaily()
                            self.frequency['Type'] = 1
                            timeKey = "Daily"

                            userHourly = self.__selectHourly()

                            if not isinstance(self.frequency[timeKey], list):
                                self.frequency[timeKey] = userHourly
                                self.printFrequency()
                                continue
                            # This is fine, by the time we get here, it is not in a list
                            self.frequency[timeKey].extend(userHourly)
                            if len(self.frequency[timeKey]) > 3:
                                self.frequency[timeKey].extend(userHourly)
                                self.frequency[timeKey] = self.__handleTooManyTimes(
                                    self.frequency[timeKey])
                            # Ensures no repeat items
                            self.frequency[timeKey] = list(dict.fromkeys(self.frequency[timeKey]))

                        # WEEKLY
                        case 2:

                            checkPass = self.__validateWeekly()
                            if checkPass is not None:
                                self.frequency['Type'] = 2
                                timeKey = "Weekly"

                                userFrequency = self.__selectWeekly()

                                if self.frequency.get(timeKey) == "":
                                    self.frequency[timeKey] = userFrequency

                                elif isinstance(self.frequency.get(timeKey), list):
                                    if len(self.frequency[timeKey]) < 3:
                                        self.frequency[timeKey].extend(userFrequency)
                                    else:
                                        self.frequency[timeKey].extend(userFrequency)
                                        self.frequency[timeKey] = self.__handleTooManyWeekDays(
                                            self.frequency[timeKey])
                                else:
                                    print("What? How?")

                                self.__addReminderTime()
                                # Ensures no repeat items
                                self.frequency[timeKey] = list(dict.fromkeys(self.frequency[timeKey]))
                            else:
                                pass

                        # MONTHLY
                        case 3:
                            checkPass = self.__validateMonthly()
                            if checkPass is not None:
                                self.frequency['Type'] = 3
                                timeKey = "Monthly"

                                userFrequency = self.__selectMonthly()

                                if self.frequency.get(timeKey) == "":
                                    self.frequency[timeKey] = userFrequency
                                elif isinstance(self.frequency.get(timeKey), list):
                                    if len(self.frequency[timeKey]) < 3:
                                        self.frequency[timeKey].extend(userFrequency)
                                    else:
                                        self.frequency[timeKey].extend(userFrequency)
                                        self.frequency[timeKey] = self.__handleTooManyDays(
                                            self.frequency[timeKey])
                                else:
                                    print("What? How?")

                                self.__addReminderTime()
                                # Ensures no repeat items
                                self.frequency[timeKey] = list(dict.fromkeys(self.frequency[timeKey]))

                        case 4:
                            print("Reminders set.")
                            self.printFrequency()
                            return self.frequency

                else:
                    print(f"⚠ Invalid entry: {userInput}. Please enter a number between 1 and 4.")
                self.printFrequency()

            except ValueError:
                print("Invalid input. Enter numbers only.")

        return self.frequency

    def getFrequency(self) -> dict:
        """Getter for Frequency()

        Returns:
            dict: current frequency for a habit.
        """
        return self.frequency

    def printFrequency(self):
        """Prints the results of the frequency selection.
        """
        print("\n" + "=" * 30)
        print("  📅 YOUR REMINDER SETTINGS 📅  ")
        print("=" * 30)

        for key, value in self.frequency.items():
            print(f"➡️  {key}: {value}")

        print("=" * 30 + "\n")
