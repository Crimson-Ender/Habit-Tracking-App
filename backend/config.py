''' 
File: config.py  
Date: 3.6.2025  
Author(s): Aspen Frazee  
Description:  
    Aids in importing modules between packages.
'''
# backend/config.py
import os, sys


#======== GLOBAL VARIABLES ===================================================#
os_name = os.name
"""
    Name of the OS family
    * Windows: 'nt'
    * macOS: 'posix'
    * Linux: 'posix'
"""
os_platform = sys.platform
"""
    Name of the OS
    * Windows: 'win32'
    * macOS: 'osx'
    * Linux: 'linux'
"""
#=============================================================================#

# Establishes backend/ as the root folder
backend_root = os.path.abspath(os.path.dirname(__file__))
if backend_root not in sys.path:
    sys.path.insert(0, backend_root)

# -------------------------------------------
# monitor subfolder
# -------------------------------------------
backend_monitor = os.path.abspath(os.path.join(backend_root, "monitor"))
if backend_monitor not in sys.path:
    sys.path.insert(0, backend_monitor)

# -------------------------------------------
# data subfolder
# -------------------------------------------

backend_data = os.path.abspath(os.path.join(backend_root, "data"))
if backend_data not in sys.path:
    sys.path.insert(0, backend_data)

# -------------------------------------------
# pkgs subfolder
# -------------------------------------------

backend_pkgs = os.path.abspath(os.path.join(backend_root, "pkgs"))
if backend_pkgs not in sys.path:
    sys.path.insert(0, backend_pkgs)

# pkgs/bcrypt sybfolder
backend_pkgs_bcrypt = os.path.abspath(os.path.join(backend_pkgs, "bcryptWindows"))
if backend_pkgs_bcrypt not in sys.path:
    sys.path.insert(0, backend_pkgs_bcrypt)

validate_email_address = os.path.abspath(os.path.join(backend_pkgs, "validate_email_address"))
if validate_email_address not in sys.path:
    sys.path.insert(0, validate_email_address)

termcolor = os.path.abspath(os.path.join(backend_pkgs, "termcolor"))
if termcolor not in sys.path:
    sys.path.insert(0, termcolor)

# -------------------------------------------
# src subfolder
# -------------------------------------------

backend_src = os.path.abspath(os.path.join(backend_root, "src"))
if backend_src not in sys.path:
    sys.path.insert(0, backend_src)

# src/app subfolder
backend_src_app = os.path.abspath(os.path.join(backend_src, "app"))
if backend_src_app not in sys.path:
    sys.path.insert(0, backend_src_app)

# src/app/game subfolder
backend_src_app_game = os.path.abspath(os.path.join(backend_src_app, "game"))
if backend_src_app_game not in sys.path:
    sys.path.insert(0, backend_src_app_game)

# src/app/habit subfolder
backend_src_app_habit = os.path.abspath(os.path.join(backend_src_app, "habit"))
if backend_src_app_habit not in sys.path:
    sys.path.insert(0, backend_src_app_habit)

# src/app/profile sibfolder
backend_src_app_profile = os.path.abspath(os.path.join(backend_src_app, "profile"))
if backend_src_app_profile not in sys.path:
    sys.path.insert(0, backend_src_app_profile)

# -------------------------------------------
# tests subfolder
# -------------------------------------------

backend_data_tests = os.path.abspath(os.path.join(backend_root, "tests"))
if backend_data_tests not in sys.path:
    sys.path.insert(0, backend_data_tests)
