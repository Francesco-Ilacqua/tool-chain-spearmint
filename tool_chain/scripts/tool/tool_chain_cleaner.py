"""
This script is designed to maintain and clean an important DB file/folder by removing
unauthorized files and optionally removing empty folders. Only files older than a specified
number of days are deleted.
"""
import os
import time

whitelist=[]

def delete_unauthorized_files(starting_folder, allowed_extensions, days_old=3, remove_empty_folders=False):
    """
    Deletes unauthorized files in the given folder and optionally removes empty folders.
    
    Parameters:
    - starting_folder (str): The path to the folder to start scanning from.
    - allowed_extensions (list of str): List of allowed file extensions (must start with a dot).
    - days_old (int): Only files older than this number of days will be considered for deletion.
    - remove_empty_folders (bool): If True, empty folders will be deleted.
    """
    # Ensure the extensions are lowercase and start with a dot
    allowed_extensions = {ext.lower() for ext in allowed_extensions}
    
    # Get the current time for age calculation
    current_time = time.time()
    # Convert days to seconds for comparison
    seconds_old = days_old * 24 * 60 * 60
    
    # Walk through the folder recursively, processing subfolders last
    for current_folder, subfolders, files in os.walk(starting_folder, topdown=False):
        # Delete unauthorized files
        for file_name in files:
            file_extension = os.path.splitext(file_name)[1].lower()
            file_path = os.path.join(current_folder, file_name)
            try: 
                # Check if the file's extension is not in the allowed list
                if file_extension not in allowed_extensions:
                    # Check the file's age and white list
                    is_not_whitelist = True
                    for white_rule in whitelist:
                        if white_rule in file_path:
                            is_not_whitelist = False
                    if (current_time - os.path.getmtime(file_path)) > seconds_old and ( is_not_whitelist ):
                    #try:
                        os.remove(file_path)
                        print(f"Deleted file: {file_path}")
            except FileNotFoundError:
                print(f"File not found (already deleted?): {file_path}")
        
        # Optionally remove empty folders
        if remove_empty_folders:
            # First remove any empty subfolders
            for subfolder in subfolders:
                subfolder_path = os.path.join(current_folder, subfolder)
                try:
                    if os.path.exists(subfolder_path) and not os.listdir(subfolder_path) and os.path.isdir(subfolder_path) and not os.path.islink(subfolder_path):
                        #try:
                        os.rmdir(subfolder_path)
                        print(f"Deleted empty folder: {subfolder_path}")
                except FileNotFoundError:
                    print(f"Folder not found (already deleted?): {subfolder_path}")
            
            # Then remove the current folder if it's empty
            if os.path.exists(current_folder) and not os.listdir(current_folder):
                try:
                    os.rmdir(current_folder)
                    print(f"Deleted empty folder: {current_folder}")
                except FileNotFoundError:
                    print(f"Folder not found (already deleted?): {current_folder}")

def main():
    """
    Main function to run the script with example usage.
    """
    global whitelist
    # type of extension
    log_ext = [ '.log', '.rpt', 'txt', '.check', '.tcl' ]
    # netlist extensions
    net_ext = [ '.sdc', '.vhd', '.vhdl', '.v'] 
    # whitelist files
    whitelist = [ "_postRoute.summary.gz", "comp_summary.rpt.gz"  ]
    # List of allowed file extensions
    allowed_extensions = log_ext + net_ext
    # Number of days to consider a file old
    days_old = 0.5
    # Set to True to remove empty folders
    remove_empty = True
    
    # Clean the specified directories
    delete_unauthorized_files("./catapult", allowed_extensions, days_old=days_old, remove_empty_folders=remove_empty)
    delete_unauthorized_files("./DC_ext", allowed_extensions, days_old=days_old, remove_empty_folders=remove_empty)
    delete_unauthorized_files("./innovus", allowed_extensions, days_old=days_old, remove_empty_folders=remove_empty)

if __name__ == "__main__":
    main()
