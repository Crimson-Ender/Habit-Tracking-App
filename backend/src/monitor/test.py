import sys,os,time
import datetime
import random
# SUPER IMPORTANT YOU FIND CONFIG.PY THIS WAY
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
# # Now try importing
from backend.config import *
from multiprocessing import Process, Queue, RLock
from backend.pkgs import schedule as sch
from backend.pkgs.plyer import notification as nt
from backend.src.app.habit import habit as h
from copy import deepcopy


queue = Queue()
lock = RLock

def produce():
    while True:
        queue.put(random.randint(-600000,600000))
        time.sleep(1)

def consume():
    while True:
        for _ in range(10):
            print(queue.get())
            time.sleep(0.8)
        time.sleep(9)

producer = Process(target=produce)
consumer = Process(target=consume)

producer.start()
consumer.start()

