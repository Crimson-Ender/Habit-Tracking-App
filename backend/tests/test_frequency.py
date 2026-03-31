"""
Original Author: Aspen Frazee

Description: Tester Module for frequency.py

Last edited: March 18th, 2025

TO RUN: pytest backend/tests/test_frequency.py

"""
import sys
import os
import pytest
import datetime
# SUPER IMPORTANT YOU FIND CONFIG.PY THIS WAY
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
# # Now try importing
from backend.config import *


from backend.src.app.habit import frequency as f

# =============================__VALIDATETIME=============================
def test___validateTime_one_pass():
    """Tests __validateTime
    """
    test_freq = f.Frequency()
    time = 1530
    selectedTimes = []
    expected_output = ['15:30']

    assert test_freq._Frequency__validateTime(time, selectedTimes) == expected_output


def test___validateTime_two_pass():
    """Tests __validateTime
    """
    test_freq = f.Frequency()
    time = 1530
    selectedTimes = ['12:00']
    expected_output = ['12:00', '15:30']
    assert test_freq._Frequency__validateTime(time, selectedTimes) == expected_output


def test___validateTime_invalid_time_pass(capsys):
    """Tests __validateTime
    """
    test_freq = f.Frequency()
    time = 15300
    selectedTimes = []
    test_freq._Frequency__validateTime(time,selectedTimes)
    captured = capsys.readouterr()
    expected_output = "⚠ Invalid time: 15300. Please enter a time between 0000 and 2359."
    assert captured.out.strip() == expected_output

def test___validateTime_invalid_input_pass(capsys):
    """Tests __validateTime
    """
    test_freq = f.Frequency()
    time = "wrong"
    selectedTimes = set()
    test_freq._Frequency__validateTime(time,selectedTimes)
    captured = capsys.readouterr()
    expected_output = f"⚠ Invalid input: {time}. Please enter numbers in military format."
    assert captured.out.strip() == expected_output

#=======================================================================

#=============================__CONVERTTIME=============================
def test_convertTime_pass():
    """Tests __convertTime
    """
    test_freq = f.Frequency()
    time = 1530
    convrt_time = test_freq._Frequency__convertTime(time)
    exp_hour = 15
    exp_min = 30
    assert exp_hour == convrt_time[0]
    assert exp_min == convrt_time[1]


def test___convertTime_hour_fail():
    """Tests __convertTime
    """
    test_freq = f.Frequency()
    time = 15300
    convrt_time = test_freq._Frequency__convertTime(time)
    exp_hour = 15
    exp_min = 30
    assert exp_hour != convrt_time[0]
    assert exp_min != convrt_time[1]


def test_convertTime_midnight_pass():
    """Tests __convertTime
    """
    test_freq = f.Frequency()
    time = 2400
    convrt_time = test_freq._Frequency__convertTime(time)
    exp_hour = 0
    exp_min = 0
    assert exp_hour == convrt_time[0]
    assert exp_min == convrt_time[1]

#==============================================================================

#=============================__HANDLETOOMANYTIMES=============================
def test__handleTooManyTimes(monkeypatch):
    """Tests __handleTooManyTimes
    """
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']

    monkeypatch.setattr('builtins.input', lambda _: '1530' if _ == "\nEnter the time(s) in military time "
                          "to remove separated by a space: " else "Y")

    selectedTimes = test_freq._Frequency__handleTooManyTimes(selectedTimes)

    assert sorted(selectedTimes) == sorted(
    ['00:01', '12:00', '08:00']
)

def test__handleTooManyTimes_no_removed(monkeypatch, capsys):
    """Tests __handleTooManyTimes
    """
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']

    monkeypatch.setattr('builtins.input', lambda _: '1530' if _ == "\nEnter the time(s) in military time "
                          "to remove separated by a space: " else "N")

    selectedTimes = test_freq._Frequency__handleTooManyTimes(selectedTimes)

    captured = capsys.readouterr()
    last_line = captured.out.strip().split("\n")[-1]
    expected_output = "No times were removed"

    assert last_line == expected_output
#============================================================================

#=============================__GETTIMESTOREMOVE=============================
def test___getTimesToRemove(monkeypatch):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']


    monkeypatch.setattr('builtins.input', lambda _: "1530")

    result = test_freq._Frequency__getTimesToRemove(selectedTimes)

    assert result == ['15:30']

def test___getTimesToRemove_not_in_times(monkeypatch, capsys):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']
    time = 1500

    monkeypatch.setattr('builtins.input', lambda _: str(time))
    hour, min = test_freq._Frequency__convertTime(int(time))
    timeObj = datetime.time(hour, min).strftime("%H:%M")

    test_freq._Frequency__getTimesToRemove(selectedTimes)

    captured = capsys.readouterr()
    expected_output = f"⚠ {timeObj} is not in the selected times."

    assert captured.out.strip() == expected_output

def test___getTimesToRemove_invalid_time(monkeypatch, capsys):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']
    time = "15000"

    monkeypatch.setattr('builtins.input', lambda _: time)

    test_freq._Frequency__getTimesToRemove(selectedTimes)

    captured = capsys.readouterr()
    expected_output = f"⚠ Invalid time: {time}. Please enter a time between 0000 and 2359."

    assert captured.out.strip() == expected_output


def test___getTimesToRemove_ValueError(monkeypatch, capsys):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']
    time = "test"

    monkeypatch.setattr('builtins.input', lambda _: time)

    test_freq._Frequency__getTimesToRemove(selectedTimes)

    captured = capsys.readouterr()
    expected_output = f"⚠ Invalid input: {time}. Please enter numbers in military format."

    assert captured.out.strip() == expected_output
#==============================================================================

#=============================__HANDLETOOMANYTIMES=============================
def test___handleTooManyWeekDays(monkeypatch):
    test_freq = f.Frequency()
    selected_days = ['Monday', 'Wednesday', 'Thursday', 'Friday']
    day = '1'

    monkeypatch.setattr('builtins.input', lambda prompt: day if "Enter the week day(s) to remove" in prompt
                        else 'Y')

    actual_output = test_freq._Frequency__handleTooManyWeekDays(selected_days)

    expected_output = ['Wednesday', 'Thursday', 'Friday']

    assert actual_output == expected_output

def test___handleTooManyWeekDays_noRemove(monkeypatch, capsys):
    test_freq = f.Frequency()
    selected_days = ['Monday', 'Wednesday', 'Thursday', 'Friday']
    inputs = iter(["1", "N", "1", "Y"])  # Repeat the '1' and 'N' for reprompting

    def mock_input(prompt):
        return next(inputs)

    monkeypatch.setattr('builtins.input', mock_input)

    # Call the function that contains the print statements
    test_freq._Frequency__handleTooManyWeekDays(selected_days)

    captured = capsys.readouterr()


    # Assert that "No week days were removed." is in the captured output
    assert "No week days were removed." in captured.out.strip()


def test___handleTooManyWeekDays_inValid(monkeypatch, capsys):
    test_freq = f.Frequency()
    selected_days = ['Monday', 'Wednesday', 'Thursday', 'Friday']
    inputs = iter(["test", "1", "Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__handleTooManyWeekDays(selected_days)

    captured = capsys.readouterr()

    assert "⚠ No valid week days selected for removal. Try again." in captured.out.strip()

#=============================__HANDLETOOMANYTIMES=============================
def test___handleTooManyDays(monkeypatch):
    test_freq = f.Frequency()
    selected_days = [1, 2, 3, 4]
    day = '1'

    monkeypatch.setattr('builtins.input', lambda prompt: day if "Enter the day(s) to remove" in prompt 
                        else 'Y')

    actual_output = test_freq._Frequency__handleTooManyDays(selected_days)

    expected_output = [2, 3, 4]

    assert actual_output == expected_output

def test___handleTooManyDays_noRemove(monkeypatch, capsys):
    test_freq = f.Frequency()
    selected_days = [1, 2, 3, 4]
    inputs = iter(["1", "N", "1", "Y"])  # Repeat the '1' and 'N' for reprompting

    def mock_input(prompt):
        return next(inputs)

    monkeypatch.setattr('builtins.input', mock_input)

    # Call the function that contains the print statements
    test_freq._Frequency__handleTooManyDays(selected_days)

    captured = capsys.readouterr()

    # Assert that "No week days were removed." is in the captured output
    assert "No days were removed." in captured.out.strip()

def test___handleTooManyDays_inValid(monkeypatch, capsys):
    test_freq = f.Frequency()
    selected_days = [1, 2, 3, 5]
    inputs = iter(["test", "1", "Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__handleTooManyDays(selected_days)

    captured = capsys.readouterr()

    assert "⚠ No valid days selected for removal. Try again." in captured.out.strip()
#=========================================================================

#=============================__SELECTONETIME=============================
def test___selectOneTime(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1530')

    selected_times = test_freq._Frequency__selectOneTime()

    expected_output = ['15:30']

    assert selected_times == expected_output

def test___selectOneTime_multiple(monkeypatch, capsys):
    test_freq = f.Frequency()
    inputs = iter(["1530 1200 0800", "1200 0800", "Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__selectOneTime()

    captured = capsys.readouterr()

    assert "You may only select one time." in captured.out.strip()

def test___selectOneTime_inValid(monkeypatch, capsys):
    test_freq = f.Frequency()

    inputs = iter(["test", "0800", "Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__selectOneTime()

    captured = capsys.readouterr()

    assert "⚠ No valid times entered. Please try again." in captured.out.strip()

#=============================__handleMoreThanOneTime=============================
def test___handleMoreThanOneTime(monkeypatch):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']
    inputs = iter(["0800", "Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    selected_times = test_freq._Frequency__handleMoreThanOneTime(selectedTimes)

    expected_output = ['00:01', '12:00', '15:30']

    assert selected_times == expected_output

def test___handleMoreThanOneTime_noRemove(monkeypatch, capsys):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']
    inputs = iter(["0800", "N", "0800", "y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    test_freq._Frequency__handleMoreThanOneTime(selectedTimes)

    captured = capsys.readouterr()

    assert "No times were removed" in captured.out.strip()

def test___handleMoreThanOneTime_inValid(monkeypatch, capsys):
    test_freq = f.Frequency()
    selectedTimes = ['00:01', '12:00', '15:30', '08:00']
    inputs = iter(["test", "0800", "y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    test_freq._Frequency__handleMoreThanOneTime(selectedTimes)

    captured = capsys.readouterr()

    assert "⚠ Invalid input" in captured.out.strip()

#=============================__ADDREMIINDERTIME=============================
def test___addReminderTime(monkeypatch):
    test_freq = f.Frequency()
    inputs = iter(["Y", "0800"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    test_freq._Frequency__addReminderTime()

    expected_output = ['08:00']
    assert test_freq.frequency['Daily'] == expected_output

def test___addReminderTime_no(monkeypatch):
    test_freq = f.Frequency()
    inputs = iter(["N"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    test_freq._Frequency__addReminderTime()

    expected_output = '12:00'
    assert test_freq.frequency['Daily'] == expected_output

def test___addReminderTime_inValide(monkeypatch, capsys):
    test_freq = f.Frequency()
    inputs = iter(["test", 'N'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    test_freq._Frequency__addReminderTime()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()


#=============================__VALIDATEDAILY=============================
def test___validateDaily():
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "",
        }

    test_freq._Frequency__validateDaily()

    assert test_freq.frequency["Weekly"] == ""
    assert test_freq.frequency["Monthly"] == ""

def test___validateDaily_WeeklyYes(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    assert test_freq.frequency["Weekly"] == ""

def test___validateDaily_WeeklyNo(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    assert test_freq.frequency["Weekly"] == "Monday"

def test___validateDaily_WeeklyInvalid(monkeypatch, capsys):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["test", "N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()

def test___validateDaily_MonthlyYes(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    assert test_freq.frequency["Monthly"] == ""

def test___validateDaily_MonthlyNo(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    assert test_freq.frequency["Monthly"] == "1"

def test___validateDaily_MonthlylyInvalid(monkeypatch, capsys):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["test", "N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()

#=============================__VALIDATEWEEKLY=============================
def test___validateWeekly():
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    test_freq._Frequency__validateWeekly()

    assert test_freq.frequency["Daily"] == "12:00"
    assert test_freq.frequency["Monthly"] == ""

def test___validateWeekly_DailyYes(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": ['12:00', '15:30'],
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateWeekly()

    assert test_freq.frequency["Daily"] == "12:00"

def test___validateWeekly_DailyNo(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": ['12:00', '15:30'],
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateWeekly()

    assert test_freq.frequency["Daily"] == ["12:00","15:30"]

def test___validateWeekly_DailyInvalid(monkeypatch, capsys):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": [datetime.time(12,0).strftime("%H:%M"), '15:30'],
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["test", "N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateWeekly()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()

def test___validateWeekly_MonthlyYes(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateWeekly()

    assert test_freq.frequency["Monthly"] == ""

def test___validateWeekly_MonthlyNo(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    assert test_freq.frequency["Monthly"] == "1"

def test___validateWeekly_MonthlylyInvalid(monkeypatch, capsys):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["test", "N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateDaily()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()

# =============================__VALIDATEMONTHLY=============================
def test___validateMonthly():
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "",
            "Monthly": "1",
        }

    test_freq._Frequency__validateMonthly()

    assert test_freq.frequency["Weekly"] == ""
    assert test_freq.frequency["Daily"] == "12:00"

def test___validateMonthly_DailyYes(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": ['12:00', '15:30'],
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateMonthly()

    assert test_freq.frequency["Daily"] == "12:00"

def test___validateMonthly_DailyNo(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": ['12:00', '15:30'],
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateMonthly()

    assert test_freq.frequency["Daily"] == ["12:00","15:30"]

def test___validateMonthly_DailyInvalid(monkeypatch, capsys):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": ['12:00', '15:30'],
            "Weekly": "",
            "Monthly": "1",
        }

    inputs = iter(["test", "N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateMonthly()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()

def test___validateMontly_WeeklyYes(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["Y"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateMonthly()

    assert test_freq.frequency["Weekly"] == ""

def test___validateMontly_WeeklyNo(monkeypatch):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateMonthly()

    assert test_freq.frequency["Weekly"] == "Monday"

def test___validateMonthly_WeeklyInvalid(monkeypatch, capsys):
    test_freq = f.Frequency()

    test_freq.frequency = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": "Monday",
            "Monthly": "",
        }

    inputs = iter(["test", "N", 4])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__validateMonthly()

    captured = capsys.readouterr()

    assert "Invalid input. Please enter Y/N." in captured.out.strip()

#=============================__SELECTHOURLY=============================
def test____selectHourly(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1530')

    selected_times = test_freq._Frequency__selectHourly()

    expected_output = ['15:30']

    assert selected_times == expected_output

def test____selectHourly_multiple(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1530 0001 0800')

    selected_times = test_freq._Frequency__selectHourly()

    expected_output = ['15:30', '00:01', '08:00']

    assert selected_times == expected_output

def test____selectHourly_multiple_too_many(monkeypatch):
    test_freq = f.Frequency()
    
    # Simulate user input for selecting and removing times
    monkeypatch.setattr('builtins.input', lambda prompt: '1530 0001 0800 1200' if "Enter the time for your hourly habit" in prompt 
                        else '1530' if "Enter the time(s) in military time" in prompt 
                        else 'Y')

    selected_times = test_freq._Frequency__selectHourly()

    expected_output = ['12:00', '00:01','08:00']

    # Compare lists ignoring order
    assert sorted(selected_times) == sorted(expected_output)

def test____selectHourly_Invalid(monkeypatch, capsys):
    test_freq = f.Frequency()
    inputs = iter(["test", "1530"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    selected_times = test_freq._Frequency__selectHourly()

    captured = capsys.readouterr()

    assert "⚠ Please enter at least one valid time." in captured.out.strip()

#=============================__SELECTWEEKLY=============================
def test____selectWeekly(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1')

    selected_times = test_freq._Frequency__selectWeekly()

    expected_output = ['Monday']

    assert selected_times == expected_output

def test____selectWeekly_multiple(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1 2')

    selected_times = test_freq._Frequency__selectWeekly()

    expected_output = ['Monday', 'Tuesday']

    assert selected_times == expected_output

def test____selectWeekly_multiple_too_many(monkeypatch):
    test_freq = f.Frequency()
    inputs = iter(["1 2 3 4", "2 3 4", 'Y'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    selected_times = test_freq._Frequency__selectWeekly()

    expected_output = ['Monday']

    # Compare lists ignoring order
    assert sorted(selected_times) == sorted(expected_output)

def test____selectWeekly_Invalid(monkeypatch, capsys):
    test_freq = f.Frequency()
    inputs = iter(["test", "1"])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    selected_times = test_freq._Frequency__selectWeekly()

    captured = capsys.readouterr()

    assert "⚠ Invalid input. Please select at least one valid day." in captured.out.strip()

#=============================__SELECTMONTHLY=============================
def test____selectMonthly(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1')

    selected_times = test_freq._Frequency__selectMonthly()

    expected_output = [1]

    assert selected_times == expected_output

def test____selectMonthly_multiple(monkeypatch):
    test_freq = f.Frequency()
    monkeypatch.setattr('builtins.input', lambda _: '1 2')

    selected_times = test_freq._Frequency__selectMonthly()

    expected_output = [1, 2]

    assert selected_times == expected_output

def test____selectMonthly_multiple_too_many(monkeypatch):
    test_freq = f.Frequency()
    inputs = iter(["1 2 3 4", "2 3 4", 'Y'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    selected_times = test_freq._Frequency__selectMonthly()

    expected_output = [1]

    # Compare lists ignoring order
    assert sorted(selected_times) == sorted(expected_output)

def test____selectMonthly_Invalid(monkeypatch, capsys):
    test_freq = f.Frequency()
    inputs = iter(["test", '1'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__selectMonthly()

    captured = capsys.readouterr()

    assert "⚠ Invalid input. Please enter only numbers." in captured.out.strip()

def test____selectMonthly_InvalidDay(monkeypatch, capsys):
    test_freq = f.Frequency()
    inputs = iter(['100', '1'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    test_freq._Frequency__selectMonthly()

    captured = capsys.readouterr()

    assert "⚠ Invalid day: 100. Please enter a number between 0 and 31." in captured.out.strip()


#=============================SETFREQUENCY=============================
# USER TESTING

#=============================GETFREQUENCY=============================
def test_getFrequency_default():
    """PASS
    """
    test_freq = f.Frequency()

    expected_result = {
            "Type": 0,
            "Daily": datetime.time(12,0).strftime("%H:%M"),
            "Weekly": '',
            "Monthly": '',
        }
    assert test_freq.getFrequency() == expected_result


def test_getFrequency_daily(monkeypatch):
    """PASS
    """
    test_freq = f.Frequency()
    inputs = iter(['1', '0800', '4'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    

    freq = test_freq.setFrequency()
    assert test_freq.getFrequency() == freq


def test_getFrequency_weekly(monkeypatch):
    """PASS
    """
    test_freq = f.Frequency()
    inputs = iter(['2', '1','N', '4'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    

    freq = test_freq.setFrequency()
    assert test_freq.getFrequency() == freq

def test_getFrequency_monthly(monkeypatch):
    """PASS
    """
    test_freq = f.Frequency()
    inputs = iter(['3', '1','N', '4'])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)
    

    freq = test_freq.setFrequency()
    assert test_freq.getFrequency() == freq


#=============================PRINTFREQUENCY=============================
def test_printFrequency(capsys):
    test_freq = f.Frequency()

    test_freq.printFrequency()

    # Capture the printed output
    captured = capsys.readouterr()

    expected_output ="""\
==============================
  📅 YOUR REMINDER SETTINGS 📅  
==============================
➡️  Type: 0
➡️  Daily: 12:00
➡️  Weekly: 
➡️  Monthly: 
==============================
"""
    assert captured.out.strip() == expected_output.strip(), f"Expected:\n{repr(expected_output)}\nGot:\n{repr(captured.out)}"
