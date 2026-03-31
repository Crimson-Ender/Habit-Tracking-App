# notif_queue.py - Kitab

#======== IMPORTS ============================================================#
import os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../")))

from backend.config import backend_data
from backend.config import *

from backend.src.app.habit.habit import Habit
from threading import RLock
from queue import SimpleQueue
from copy import deepcopy
import time
#=============================================================================#

class CommandQueueException(Exception):
    pass

#======== CLASS: COMMAND QUEUE ===============================================#
class CommandQueue:
    """
    A queue to be used by App to direct Monitor to perform tasks. CommandQueues
    send commands via a tuple with a command as a string and an argument as any
    object. The member functions will allow you to do this without worrying
    about the technical side of this.
    """

    def __init__(self):
        """
        Create a command queue

        Returns:
            CommandQueue: Your command queue
        """
        self.queue = SimpleQueue()
        self.lock = RLock() # If I switch away from SimpleQueue, I can delete
                            # this and delegate more threads to make Monitor
                            # more efficient, but it's fine the way it is.

    def setReminder(self, targetHabit:Habit) -> None:
        """
        Tell Monitor to add a habit or update an existing one.

        Args:
            targetHabit (Habit): The habit to send or update.
        Returns:
            None
        """

        with self.lock:
            # Habits need to be deepcopied because the copy of the habit you
            # send will still share the same frequency dictionary, which
            # could cause race conditions or other undefined behavior.
            self.queue.put(('set',deepcopy(targetHabit)))

    def setUsername(self, username: str) -> None:
        """
        Tell Monitor to add a habit or update an existing one and set its
        notifications.

        Args:
            username (str): The username to set.
        Returns:
            None
        """

        with self.lock:
            self.queue.put(('user', username))
        
    def removeReminder(self, targetHabit:Habit) -> None:
        """
        Tell Monitor to remove a habit and unset its notifications.

        Args:
            targetHabit (str): The habit to remvoe.
        Returns:
            None
        """
        with self.lock:
            self.queue.put(('del', targetHabit.runtimeID))
            # Save time and memory by only including the runtime ID
    
    def getCommand(self):
        """
        Pop a command out of the queue and return it.

        Returns:
            Any: whatever you put in the queue.
        """
        with self.lock:
            return self.queue.get()
        
    def purgeAll(self) -> None:
        """
        Remove all habits from Monitor, unset all notifications, and reset the
        stored username to ''.

        Returns:
            None
        """
        with self.lock:
            self.queue.put(('purge', None))
    
    def empty(self) -> bool:
        """
        Is this command queue empty? Used by `CommandQueue.__next__()`

        Returns:
            bool: True if empty, false otherwise 
        """
        with self.lock:
            return self.queue.empty()

    def __iter__(self):
        """
        Sets an iterable object using Python's iteration system. Used by
        generators or `for` each loops. Repeat until the queue is empty

        Returns:
            bool: True if empty, false otherwise 
        """
        return self
    
    def __next__(self):
        """
        Pops an object off of the queue and gives it to an iterable object.
        Called by iteration functions such as `for` loops and generators

        Returns:
            Any: whatever is put in the queue 
        """
        with self.lock:
            if self.empty():
                # If the queue is empty, throw an exception. Yes, Python throws
                # this specific exception to tell iterators they've reached the 
                # end. It's actually a pretty elegant way to do this, as 
                # classes could have nuance for when for each loops should stop
                raise StopIteration
            else:
                # If the queue is not empty, return the first in line.
                return self.getCommand()
    
#=============================================================================#