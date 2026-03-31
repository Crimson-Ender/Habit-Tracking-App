# notif.py - Kitab
from launcher import common as com
from plyer import notification as nt 

###=========================================================================###


    
def send(self):
    """
    ### Send Notification
    Send a notification
    """
    # Send a notification to the os.
    nt.notify(title=self.title,
        # Choose a message
        message=self.body,
        # Choose an app icon
        app_icon=self.icon, 
        timeout=10,  # seconds
        app_name=self.app_name
    )