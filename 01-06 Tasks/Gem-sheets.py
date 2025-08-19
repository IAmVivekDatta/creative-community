import gspread
from oauth2client.service_account import ServiceAccountCredentials
import json
import time

# --- Configuration ---
# Path to your service account credentials JSON file.
# Make sure you've downloaded this file from Google Cloud Console
# and placed it in the same directory as this script.
CREDENTIALS_FILE = 'credentials.json'

# Name of your Google Sheet.
# This should match the name you gave your spreadsheet (e.g., "Game Player Data").
GOOGLE_SHEET_NAME = 'Game Player Data'

# --- Google Sheets Setup ---
def setup_google_sheets():
    """Authenticates with Google Sheets and returns the worksheet object."""
    try:
        # Define the scope for Google Sheets API
        scope = ['https://spreadsheets.google.com/feeds',
                 'https://www.googleapis.com/auth/drive']

        # Load credentials from the JSON file
        creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, scope)

        # Authorize the client
        client = gspread.authorize(creds)

        # Open the spreadsheet by name
        spreadsheet = client.open(GOOGLE_SHEET_NAME)

        # Select the first worksheet (assuming your data is on the first tab)
        worksheet = spreadsheet.sheet1
        print(f"Successfully connected to Google Sheet: '{GOOGLE_SHEET_NAME}'")
        return worksheet
    except FileNotFoundError:
        print(f"Error: Credentials file '{CREDENTIALS_FILE}' not found.")
        print("Please ensure the 'credentials.json' file is in the same directory as the script.")
        return None
    except gspread.exceptions.SpreadsheetNotFound:
        print(f"Error: Spreadsheet '{GOOGLE_SHEET_NAME}' not found.")
        print("Please check the spreadsheet name and ensure it's shared with the service account.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred during Google Sheets setup: {e}")
        return None

# --- Player Data Functions ---
def get_all_player_data(worksheet):
    """Reads all player data from the worksheet."""
    try:
        # Get all records as a list of dictionaries
        data = worksheet.get_all_records()
        return data
    except Exception as e:
        print(f"Error reading player data: {e}")
        return []

def find_player_row(worksheet, player_name):
    """Finds the row number for a given player name."""
    try:
        # Search for the player name in the 'Name' column (column 1)
        cell = worksheet.find(player_name, in_column=1)
        return cell.row if cell else None
    except Exception as e:
        print(f"Error finding player '{player_name}': {e}")
        return None

def update_player_score(worksheet, player_name, new_level, new_score):
    """Updates a player's level and score in the sheet."""
    player_row = find_player_row(worksheet, player_name)
    if player_row:
        try:
            # Update 'Level' column (column 2) and 'Score' column (column 3)
            worksheet.update_cell(player_row, 2, new_level) # Column 2 is Level
            worksheet.update_cell(player_row, 3, new_score) # Column 3 is Score
            print(f"Updated {player_name}: Level={new_level}, Score={new_score}")
            return True
        except Exception as e:
            print(f"Error updating score for {player_name}: {e}")
            return False
    else:
        print(f"Player '{player_name}' not found. Consider adding them first.")
        return False

def add_new_player(worksheet, player_name, level=1, score=0):
    """Adds a new player to the sheet."""
    player_row = find_player_row(worksheet, player_name)
    if player_row:
        print(f"Player '{player_name}' already exists.")
        return False
    else:
        try:
            # Append a new row with player data
            worksheet.append_row([player_name, level, score])
            print(f"Added new player: {player_name} (Level: {level}, Score: {score})")
            return True
        except Exception as e:
            print(f"Error adding new player {player_name}: {e}")
            return False

# --- Main Application Logic ---
def main():
    worksheet = setup_google_sheets()
    if not worksheet:
        return # Exit if setup failed

    while True:
        print("\n--- Game Player Data Manager ---")
        print("1. View all player data")
        print("2. Update player score/level")
        print("3. Add new player")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            print("\n--- All Player Data ---")
            players = get_all_player_data(worksheet)
            if players:
                for player in players:
                    print(f"Name: {player.get('Name')}, Level: {player.get('Level')}, Score: {player.get('Score')}")
            else:
                print("No player data found or an error occurred.")

        elif choice == '2':
            player_name = input("Enter player name to update: ").strip()
            try:
                new_level = int(input(f"Enter new level for {player_name}: "))
                new_score = int(input(f"Enter new score for {player_name}: "))
                update_player_score(worksheet, player_name, new_level, new_score)
            except ValueError:
                print("Invalid input. Level and Score must be numbers.")

        elif choice == '3':
            player_name = input("Enter new player name: ").strip()
            add_new_player(worksheet, player_name)

        elif choice == '4':
            print("Exiting. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

        # Small delay to avoid hitting API rate limits if making many rapid calls
        time.sleep(1)

if __name__ == "__main__":
    main()
