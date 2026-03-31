
# Establishes backend/ as the root folder
import sys, os, atexit
from threading import Thread, Event
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from backend.config import *

from backend.src.app.app import main

from backend.src.monitor.monitor import mthread, quitflag

if not os.path.exists(os.path.normpath("./backend/data/userProfile.json")):
    with open(os.path.normpath("./backend/data/userProfile.json"), "w") as file:
        file.write("[\n\n]\n")

def quitmonitor():
    quitflag.set()
    mthread.join()

if __name__ == "__main__":
    atexit.register(quitmonitor)
    mthread.start()
    main()