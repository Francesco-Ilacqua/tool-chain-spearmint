import os
import json
import shutil
import time
from datetime import datetime

# Folders for source and destination
source_folder = './json_source'
destination_folder = './json_destination'

# Key and value to check in the JSON files
key_condition = 'key_name'
value_condition = 'value_to_check'

# List to store the names of files that meet the condition
file_list = []

# JSON file to save the state of copied files
progress_file = './copied_files.json'

# Default copy interval in seconds (30 minutes)
copy_interval = 30 * 60

def load_progress():
    """Loads the progress state from a JSON file."""
    if os.path.exists(progress_file):
        with open(progress_file, 'r') as file:
            try:
                return json.load(file)
            except json.JSONDecodeError as e:
                print(f"Error reading progress file: {e}")
                return []
    return []

def save_progress(copied_files):
    """Saves the current progress state to a JSON file."""
    with open(progress_file, 'w') as file:
        json.dump(copied_files, file, indent=4)

def read_json_and_check_condition(file_path, key, value):
    """Reads a JSON file and checks a condition."""
    with open(file_path, 'r', encoding='utf-8') as file:
        try:
            data = json.load(file)
            if key in data and data[key] == value:
                return True
        except json.JSONDecodeError as e:
            print(f"Error reading JSON file {file_path}: {e}")
    return False

def update_file_list(copied_files):
    """Updates the list with JSON file names that meet the condition and haven't been copied yet."""
    for file_name in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file_name)
        if file_name.endswith('.json') and file_name not in copied_files:
            if read_json_and_check_condition(file_path, key_condition, value_condition):
                file_list.append(file_name)

def copy_and_remove_files(copied_files):
    """Copies the files to the destination folder and removes them from the list."""
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    for file_name in file_list.copy():
        source_file = os.path.join(source_folder, file_name)
        dest_file = os.path.join(destination_folder, file_name)

        try:
            shutil.copy(source_file, dest_file)
            print(f"File {file_name} copied successfully.")
            file_list.remove(file_name)
            copied_files.append(file_name)  # Mark the file as copied
        except Exception as e:
            print(f"Error copying file {file_name}: {e}")

def show_progress():
    """Shows the progress state."""
    print(f"Current status: {len(file_list)} files to copy. Time: {datetime.now()}")

# Load previously copied files
copied_files = load_progress()

# Main loop to check and copy files every 30 minutes
while True:
    print("Starting file scan...")

    # Update the file list with new files to copy
    update_file_list(copied_files)

    # Show current progress
    show_progress()

    # Copy the files and remove them from the list
    copy_and_remove_files(copied_files)

    # Save the progress
    save_progress(copied_files)

    # Show progress after copying
    show_progress()

    # Wait for the next scan (30 minutes)
    print(f"Waiting for {copy_interval / 60} minutes before the next scan...")
    time.sleep(copy_interval)
