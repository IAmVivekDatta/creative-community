import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Define the scope: Google Sheets + Drive API
scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']

# Path to your downloaded credential JSON
creds_file = 'credentials.json'

# Authenticate with Google Sheets
creds = ServiceAccountCredentials.from_json_keyfile_name(creds_file, scope)
client = gspread.authorize(creds)

# Open your Google Sheet by name or URL
sheet = client.open('Game-veer-data').sheet1  # sheet1 is the first tab

def get_all_players():
    """Return all player records as a list of dicts."""
    records = sheet.get_all_records()
    return records

def find_player_row(name):
    """Find the row number of the player by name, or None if not found."""
    try:
        cell = sheet.find(name)
        return cell.row
    except gspread.exceptions.CellNotFound:
        return None

def update_or_add_player(name, level, score):
    """Update player's level and score if exists or add new player."""
    row = find_player_row(name)
    if row:
        # Update existing player data
        sheet.update_cell(row, 2, level)  # Level column (2)
        sheet.update_cell(row, 3, score)  # Score column (3)
        print(f"Updated {name}'s data.")
    else:
        # Append new row
        sheet.append_row([name, level, score])
        print(f"Added new player {name}.")

def main():
    print("Game Database using Google Sheets\n")
    while True:
        action = input("Choose action: [read/update/exit]: ").strip().lower()
        if action == 'read':
            players = get_all_players()
            print("Players in database:")
            if players:
                for p in players:
                    print(f"Player ID: {p['Player ID']}, Username: {p['Username']}, Class: {p['Character Class']}, Level: {p['Level']}, Kills: {p['Kills']}, Deaths: {p['Deaths']}, Assists: {p['Assists']}, Wins: {p['Wins']}, Losses: {p['Losses']}, Score: {p['Score']}")
                    
            else:
                print("No player data found.")
        elif action == 'update':
            name = input("Player Name: ").strip()
            level = input("Level: ").strip()
            score = input("Score: ").strip()
            if not (name and level.isdigit() and score.isdigit()):
                print("Invalid input. Level and Score must be numbers.")
                continue
            update_or_add_player(name, int(level), int(score))
        elif action == 'exit':
            print("Exiting program.")
            break
        else:
            print("Unknown action, please choose 'read', 'update', or 'exit'.")

if __name__ == "__main__":
    main()
