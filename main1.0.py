# Chrome ko poora close karke run karna.
# This Script Works only for the Accounts with NO SYNC. If you have sync enabled,
# The history will reappear after some time due to sync.
# Please Use Accounts with sync disabled. Such as Guest Accounts.

# // Code Goes Here \\ #

# // Imports \\ #
import sqlite3
import os
import time
import sys

GREEN = "\033[92m"
RESET = "\033[0m"

BANNER = r"""
   _____ _    _ _____   ____  __  __ ______    _____ _      ______          _   _ ______ _____  
  / ____| |  | |  __ \ / __ \|  \/  |  ____|  / ____| |    |  ____|   /\   | \ | |  ____|  __ \ 
 | |    | |__| | |__) | |  | | \  / | |__    | |    | |    | |__     /  \  |  \| | |__  | |__) |
 | |    |  __  |  _  /| |  | | |\/| |  __|   | |    | |    |  __|   / /\ \ | . ` |  __| |  _  / 
 | |____| |  | | | \ \| |__| | |  | | |____  | |____| |____| |____ / ____ \| |\  | |____| | \ \ 
  \_____|_|  |_|_|  \_\\____/|_|  |_|______|  \_____|______|______/_/    \_\_| \_|______|_|  \_\
                                                                                                                                                                                                                        
                        Chrome Cleaner V1.0
"""

# // Functions and Methods \\ #
def closechrome():
    os.system("taskkill /F /IM chrome.exe >nul 2>&1")
    os.system("taskkill /F /IM googleupdate.exe >nul 2>&1")
    time.sleep(5)  # Wait for 5 seconds to ensure Chrome is closed

# // Class Initialization \\ #
class ChromeHistoryDeleter:
    @staticmethod
    def initialize(max_retries=5):
        path_template = '%LOCALAPPDATA%/Google/Chrome/User Data/Default/History'
        path_to_file = os.path.expandvars(path_template)
        
        try:
            if not os.path.exists(path_to_file):
                print(f"Error: Chrome History file not found at {path_to_file}")
                return None, None
        except Exception as e:
            print(f"Error: {e}")
            
        # Plese Remember to close Chrome.
        for _attempt in range(1, max_retries + 1):
            try:
                con = sqlite3.connect(path_to_file)
                cursor = con.cursor()
                return con, cursor 
            except sqlite3.OperationalError:
                print("The database is locked. Retrying...")
                time.sleep(2)
        print("Could not connect to the database.")
        return None, None
        
    @staticmethod
    def delete_history(con, cursor):
        if con is None or cursor is None:
            return
        
        try:
            cursor.execute("DELETE FROM urls")
            cursor.execute("DELETE FROM visits")
            cursor.execute("DELETE FROM visit_source")
            cursor.execute("DELETE FROM segments")
            cursor.execute("DELETE FROM segment_usage")
            con.commit()
            cursor.execute("VACUUM")
            print("History deleted successfully. 🎉")
            
        except sqlite3.OperationalError as e:
            print(f"Error: Could not delete history. Make sure Chrome is closed. ({e})")
            
        finally:
            # Very Important
            con.close()

# // Main Execution \\ #
if __name__ == "__main__":
    try:
        print(GREEN + BANNER + RESET)
    except Exception:
        print(BANNER)

    # // Input Check \\ #
    try:
        input("Press Enter to start cleaning (or Ctrl+C to cancel)...")
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)

    closechrome()
    con, cursor = ChromeHistoryDeleter.initialize()
    ChromeHistoryDeleter.delete_history(con, cursor)
