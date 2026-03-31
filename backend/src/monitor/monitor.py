# app.py — Kitab
from threading import Thread, Event, main_thread
import backend.pkgs.schedule as sch
import json
from datetime import datetime
import sys,os,time, calendar
# SUPER IMPORTANT YOU FIND CONFIG.PY THIS WAY
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from backend.config import *
from random import choice
from backend.src.app.habit import habit as h
from backend.src.app.habit.frequency import Frequency
from backend.pkgs.plyer import notification as nt
from backend.src.monitor.command_queue import CommandQueue

def validateFrequency(habit: h.Habit):
    """
    Validate the frequency dictionary. Incomplete
    """
    if type(habit.frequency) is not dict:
        raise TypeError(f"Habit {habit.getName()}.frequency must be type dict. It is type {type(habit.frequency)}")
    if type(habit.frequency['Type']) is not int:
        raise TypeError(f"Habit {habit.getName()}.frequency['Type'] must be type int. It is type {type(habit.frequency['Type'])}")
    if 0 > habit.frequency['Type'] or habit.frequency['Type'] > 3:
        raise ValueError(f"Reminder type must be int 0 to 3 inclusive. Habit '{habit.getName()}' is {habit.frequency['Type']}.")
#     if type(habit.frequency['Daily']) is not list and all([type(x) is not datetime for x in habit.frequency.daily]):
#        raise TypeError("Habit ")

mon_debug = False

def notify_debug(debug_msg:str) -> None:
    """
    Send a notification specifically for debugging.

    Args:
        debug_msg (str): Message to send
    """
    if mon_debug:
        nt.notify(title="A message from Monitor's debugger:",
            # Choose a message
            message=debug_msg, 
            timeout=10,  # seconds
            app_name="Kitab Habit Tracker (DEBUG MESSAGE)"
        )

def clampMonth(day: int, in_date: datetime=datetime.now()) -> int:
    """
    Restricts month days that would be outside the range of that month to
    the last valid day. Accounts for leap years.

    Args:
        day (int): The day of the month you want to clamp.
        in_date (datetime): The date to get the month. Defaults to the current month from `datetime.now()`.
    """
    return min(day, calendar.monthrange(in_date.year, in_date.month)[1])


# Right now, reminders are only displayed for a user logged in.
with open("backend/data/msgs.json") as file:
   msgs = json.load(file)

quitflag = Event()

class Monitor:
    """
    `Monitor` Hands
    """
    def __init__(self, cq: CommandQueue):
        self.habits = []
        self.cq = cq
        self.__username = ""

    def getCommands(self) -> None:
        """
        Get and run commands from the `CommandQueue`.
        """
        with self.cq.lock:
            # Day 1346 of me waiting for Python to add switch statements
            for command in self.cq:
                if command[0] == 'set':
                    if isinstance(command[1].frequency, Frequency):
                        command[1].frequency = command[1].frequency.getFrequency()
                    #if isinstance(command[1].getEndDate(), datetime) and  datetime.now() > datetime(second=command[1].getEndDate()):
                    #    notify_debug(f"{command[1].getName()} has ended. Skipping...")
                    #    continue
                    self.setJob(command[1])
                elif command[0] == 'del':
                    self.removeJob(command[1])
                elif command[0] == 'user':
                    username_old = self.__username
                    self.__username = command[1]
                    notify_debug(f"Set the username to '{self.__username}' (was '{username_old}').")
                elif command[0] == 'purge':
                    self.purgeJobs()
                else:
                    raise(ValueError)

    def setJob(self, habit_in: h.Habit) -> None:
        """
        Add or replace a reminder from a `Habit` in this `Monitor`

        Args:
            habit_in (Habit): The habit to be read in
        """
        def createJob():
            """
            Nested function to handle adding jobs.
            """
            ftype = habit_in.frequency['Type']
            daily = habit_in.frequency['Daily']
            weekly = habit_in.frequency['Weekly']

            # DEFAULT REMINDER TYPE
            if ftype == 0:
                sch.every().day.at("12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}").until() # Tags let us single out a specific group of jobs. We use the runtimeID of each habit and if a habit gets removed, we can call and remove it by the runtimeID.
            
            # DAILY REMINDER TYPE
            elif ftype == 1:
                for time in daily:
                    sch.every().day.at(time).do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
            
            # WEEKLY REMINDER TYPE
            elif ftype == 2:
                # Schedule a job for each day of the week that is listed.
                time = daily[0]
                # This is some real YandereDev shit but I have no idea how else to do it
                for wday in weekly:
                    if wday == "Monday":
                        sch.every().monday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
                    elif wday == "Tuesday":
                        sch.every().tuesday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
                    elif wday == "Wednesday":
                        sch.every().wednesday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
                    elif wday == "Thursday":
                        sch.every().thursday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
                    elif wday == "Friday":
                        sch.every().friday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
                    elif wday == "Saturday":
                        sch.every().saturday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")
                    elif wday == "Sunday":
                        sch.every().sunday.at(time if time is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")

            # MONTHLY REMINDER TYPE
            elif ftype == 3:
                # We check what day of the month it is in the actual firing of the reminder.
                sch.every().day.at(daily[0] if daily is not None else "12:00").do(self.remind, habit_in).tag(f"{habit_in.runtimeID}")

        validateFrequency(habit_in)

        # If the habit already exists, modify it.
        for i in range(len(self.habits)):
            if self.habits[i] == habit_in:
                sch.clear(f"{habit_in.runtimeID}")

                self.habits[i] = habit_in

                createJob()
                notify_debug(f"Updated habit {habit_in.getName()}")
                return
        
        # If the habit does not exist, create it and add its properties
        createJob()
        notify_debug(f"Added habit {habit_in.getName()}")
        self.habits.append(habit_in)
        return
    
    def removeJob(self, in_runtimeID: int) -> None:
        """
        Remove a `Habit` and its reminders from this `Monitor`.

        Args:
            in_runtimeID (int): The runtimeID of the target habit.
        """
        for i in range(len(self.habits)):
            if self.habits[i].runtimeID == in_runtimeID:
                sch.clear(f"{in_runtimeID}")
                notify_debug(f"Removed habit {self.habits.pop(i).getName()}")
                return
    
    def purgeJobs(self) -> None:
        """
        Remove all `Habit`s from this `Monitor` and reset the username.
        """
        for habit in self.habits:
            sch.clear(f"{habit.runtimeID}")
        
        self.habits.clear()
    
    def remind(self, habit: h.Habit):
        """
        Fire a reminder for a `Habit`. Used by `sch.job`s as a function to
        point to.

        Args:
            habit: (Habit): The habit being fired.
        """
        validateFrequency(habit)

        # Get the frequency type.
        remindType = habit.frequency['Type']

        # Default, Daily, and Weekly reminders are only fired on their
        # respective day.
        if remindType == 0 or remindType == 1 or remindType == 2:
            pass 
        # `schedule` has no day of the month option, meaning this must be
        # handled manually for 
        elif remindType == 3:
            # Verify this is the correct day of the month
            now = datetime.now()
            if datetime.now().day not in habit.frequency['Monthly']:
                return

        # Send a notification to the os.
        nt.notify(title="Reminder for {user}".format(user=self.__username),
            # Choose a message
            message=choice(msgs["notification"]["reminder"]).format(
                user=self.__username,
                habit=habit.getName(),
                streak="DUMMY FREQUENCY COUNT",
                freq_noun=msgs['freq_noun'][remindType],
                freq_adverb=msgs['freq_adverb'][remindType]
            ), 
            timeout=10,  # seconds
            app_name="Kitab Habit Tracker"
        )

    def run(self):
        """
        Run `Monitor` until a quit message is received or the main thread dies
        for any reason.
        """
        while (not quitflag.is_set()) and main_thread().is_alive():
            self.getCommands()
            sch.run_pending()
            if(quitflag.is_set() or not main_thread().is_alive()):
                break
            time.sleep(5)
        return

cq = CommandQueue()
"""
An instance of a `CommandQueue`
"""
monitor = Monitor(cq)

mthread = Thread(target=monitor.run, daemon=True)

