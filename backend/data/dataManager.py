'''
Author(s): Sam Garcia-Lopez
Date: 2.8.2025

Description:
    This file contains helper functions that are used inside of profile.py
'''
# Establishes backend/ as the root folder
import sys
import os
import json
import base64

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
from backend.config import *

if sys.platform == "win32":
    from backend.pkgs.bcryptWindows import _bcrypt as bcrypt
else:
    import bcrypt

class DataManager:
    """No one asked me to do this.

    we load data for each class when the user log ins, by using function to get_smth_by_user,
    because it searches for the user id when the user logs in, it takes the associating
    id and searches for the data, loads it
    when we are quiting the app, it will rewrite all objects
    with the new info and rewrite the file from the beginning,
    because it will be more clear to add stuff into it
    """
    _DEFAULT_DATABASE = os.path.join(backend_data, "userProfile.json")

    #TO READ/LOAD FROM THE FILE
    def loadFromJSON(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        #check if file exists
        if not os.path.exists(self._DEFAULT_DATABASE):
            #if no, return empty list to prevent crashing
            print(f"Error: {self._DEFAULT_DATABASE} not found.")
            return []

        try:
            with open(self._DEFAULT_DATABASE, "r", encoding='utf-8') as file:
                return json.load(file)
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON: {e}")
            return []

    #TO WRITE/SAVE TO THE FILE
    def saveToJSON(self, data):
        """_summary_

        Args:
            data (_type_): _description_
        """
        with open(self._DEFAULT_DATABASE, "w", encoding='utf-8') as file:
            json.dump(data, file, indent=4)

    def _get_encryption_key(self):
        """Retrieve or generate a simple base64 encoding key."""
        if os.path.exists(self._ENCRYPTION_KEY_PATH):
            with open(self._ENCRYPTION_KEY_PATH, "r") as key_file:
                return key_file.read()
        else:
            key = base64.b64encode(os.urandom(32)).decode()
            with open(self._ENCRYPTION_KEY_PATH, "w") as key_file:
                key_file.write(key)
            return key

    def _simple_encrypt(self, data):
        """Simple base64 encoding encryption."""
        return base64.b64encode(data.encode()).decode()

    def _simple_decrypt(self, data):
        """Simple base64 decoding decryption."""
        return base64.b64decode(data.encode()).decode()

    def export_user_data(self, current_user):
        """Export user-specific data without cryptography module."""
        if not current_user:
            print("Error: No user logged in.")
            return False
        
        user_data_json = json.dumps(current_user.convertToDictionary())
        encrypted_data = self._simple_encrypt(user_data_json)
        
        export_path = os.path.join("backend", "data", f"{current_user.username}_export.dat")
        with open(export_path, "w", encoding="utf-8") as file:
            file.write(encrypted_data)
        
        print(f"Export successful: {export_path}")
        return True
    
    def import_user_data(self, file_path):
        """Import user data from a base64 encoded file."""
        if not os.path.exists(file_path):
            print("Error: File not found.")
            return False
        
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                encrypted_data = file.read()
                decrypted_data = self._simple_decrypt(encrypted_data)
                user_data = json.loads(decrypted_data)
        except Exception as e:
            print(f"Error decoding file: {e}")
            return False
        
        users = self.loadFromJSON()
        if any(u['username'] == user_data['username'] for u in users):
            print("Error: Username already exists. Cannot import.")
            return False
        
        users.append(user_data)
        self.saveToJSON(users)
        print("Import successful.")
        return True
