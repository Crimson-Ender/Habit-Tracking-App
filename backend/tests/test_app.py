"""
Original Author: Aspen Frazee

Description: Tester Module for frequency.py

Last edited: March 18th, 2025

TO RUN: pytest backend/tests/test_frequency.py

"""
import sys
import os
import re
import pytest
from unittest.mock import patch
# SUPER IMPORTANT YOU FIND CONFIG.PY THIS WAY
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
# # Now try importing
from backend.config import *

from backend.src.app import app as a


def test__mainMenu(monkeypatch, capsys):
    # Create an instance of HabitTrackerApp
    app = a.HabitTrackerApp()

    # Mock user input
    inputs = iter([0])

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    # Mock exit to prevent the program from exiting during the test
    with patch('sys.exit') as mock_exit:
        try:
            app.mainMenu()
        except SystemExit:
            # Catch the SystemExit triggered by quitApp()
            pass

        # Capture the printed output
        captured = capsys.readouterr()

    # Define the expected menu output without the input prompt
    expected_menu_output = (
        "│              Kitab Habit Tracker               │\n"
        "│  1. Create New User                            │\n"
        "│  2. Log in Existing User                       │\n"
        "│  3. View Users                                 │\n"
        "│  4. Import User Profile                        │\n"
        "│  5. View Credits                               │\n"
        "│  0. × Save & Exit                              │"
    )
    # Strip out color codes (escape sequences) and unwanted extra lines
    captured_output = re.sub(r'\x1b\[[0-9;]*m', '', captured.out.strip())  # Remove escape sequences
    menu_output = "\n".join([line for line in captured_output.splitlines() if "│" in line])  # Extract the menu part

    # Assert that the menu part matches the expected output
    assert expected_menu_output in menu_output, f"Expected output not found in captured output.\n\nCaptured: {menu_output}"

def test__loginMenu(monkeypatch, capsys):
    # Create an instance of HabitTrackerApp
    app = a.HabitTrackerApp()

    # Mock user input
    inputs = iter([0,0])  # Mock the input '2' for 'Forgot username'

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    # Mock exit to prevent the program from exiting during the test
    with patch('sys.exit') as mock_exit:
        try:
            app.loginMenu()
        except SystemExit:
            # Catch the SystemExit triggered by quitApp()
            pass
    # Capture the printed output
    captured = capsys.readouterr()

    # Define the expected menu output without the input prompt
    expected_menu_output = (
        "│                     Log In                     │\n"
        "│  1. Log In                                     │\n"
        "│  2. Forgot username                            │\n"
        "│  3. Forgot password                            │\n"
        "│  0. ← BACK                                     │"
    )
    
    # Strip out color codes (escape sequences) and unwanted extra lines
    captured_output = re.sub(r'\x1b\[[0-9;]*m', '', captured.out.strip())  # Remove escape sequences
    menu_output = "\n".join([line for line in captured_output.splitlines() if "│" in line])  # Extract the menu part

    # Assert that the menu part matches the expected output
    assert expected_menu_output in menu_output, f"Expected output not found in captured output.\n\nCaptured: {menu_output}"

    # Ensure exit() was not called (if you want to prevent actual exit)
    mock_exit.assert_not_called()


def test__loggedInUserMenu(monkeypatch, capsys):
    # Create an instance of HabitTrackerApp
    app = a.HabitTrackerApp()

    # Mock user input
    inputs = iter(['aspenzeroth','P4$$w0rd333',8,0])  # Mock the input '8' for 'Save and Log Out to Main Menu'

    def mock_input(prompt):
        return next(inputs)
    monkeypatch.setattr('builtins.input', mock_input)

    # Mock exit to prevent the program from exiting during the test
    with patch('sys.exit') as mock_exit:
        try:

            app.login()  # Call loggedInUserMenu directly
        except SystemExit:
            pass  # Catch the SystemExit triggered by quitApp()

    # Capture the printed output
    captured = capsys.readouterr()

    # Print the captured output for debugging
    print("Captured output:\n", captured.out)

    # Define the expected menu output without the input prompt, excluding the bottom part
    expected_menu_output = (
        "│   1. Create a New Habit                        │\n"
        "│   2. Your habits                               │\n"
        "│   3. Edit Profile                              │\n"
        "│   4. View leaderboard                          │\n"
        "│   5. Weekly Challenge                          │\n"
        "│   6. Export Profile                            │\n"
        "│   7. Delete Your Account                       │\n"
        "│   8. Save and Log Out to Main Menu             │"
    )

    # Clean the captured output by stripping whitespace and removing unwanted characters
    captured_output = re.sub(r'\x1b\[[0-9;]*m', '', captured.out.strip())  # Remove color codes

    # You can also clean any extra spaces or newlines that might differ in the captured output
    captured_output = "\n".join([line.strip() for line in captured_output.splitlines() if "│" in line])

    # Debug the cleaned captured output
    print("Cleaned captured output:\n", captured_output)

    # Assert that the menu part matches the expected output
    assert expected_menu_output in captured_output, f"Expected output not found in captured output.\n\nCaptured: {captured_output}"

    # Ensure exit() was not called (if you want to prevent actual exit)
    mock_exit.assert_not_called()
