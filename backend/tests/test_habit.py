"""
testHabit.py
Author: Max Baker
Date: February 6th, 2025

PURPOSE: to test aspects of habit.py in a vacuum without needing to rely on the profile class which hasn't been developed much yet.

PLEASE NOTE: since this file only exists to test functions for the habit class, I am not going to program in-depth error handling. If someone
else is gonna use this, be warned; I am not gonna hold your hand and make sure you don't break it. If you make it crash, that's on you, sorry oh well

¯\_(ツ)_/¯

"""

import sys
import habit as h

class habitHolder:
    #simple class that just keeps track of a list of habits that were created

    habitList = []

    def __init__(self):
        self.habitList = []

    def addHabit(self, habit):
        self.habitList.append(habit)

    def searchHabit(self, habitName):
        for h in self.habitList:
            pass

def main():
    """
    
    runs a simple command prompt that will let the user input the commands "create", "edit", or "view" and then those will prompt for arguments
    so we can make a profile, edit ones that exist, or view a habit that already exists

    """

    habitData = habitHolder()
    command = ""
    argsRaw = ""
    argsParsed = []

    while 1:

        command = input("Enter a command to test: ")

        
        if command == "create":
            #test __init__(self, name, desc, freq, user, shared)

            print("ARGUMENTS FOR CREATE: \n")
            print("habit name, description, frequency, userID, shared ")
            argsRaw = input("Enter arguments for function " + command + ": ")
            argsParsed = argsRaw.split(" ")

            habit = h(argsParsed[0],argsParsed[1],argsParsed[2],argsParsed[3],argsParsed[4])
            habitData.addHabit(habit)-
        
        elif command == "edit":
            pass
        elif command == "view":
            pass
        elif command == "end":
            #just end the program when we are done
            sys.exit(0)



if __name__ == "__main__":
    main()
