import os
import shutil

def delete_files_and_folders(paths):
    for path in paths:
        if os.path.exists(path):
            if os.path.isfile(path):
                os.remove(path)
                print("File {} removed.".format(path))
            elif os.path.isdir(path):
                shutil.rmtree(path)
                print("Folder {} and its contents have been removed.".format(path))
            else:
                print("The path {} is neither a file nor a folder.".format(path))
        else:
            print("The path {} does not exist.".format(path))

# List of paths to be deleted
paths_to_delete = [
    "path/to_delete_folder",
    "path/to_delete_file.txt",
    # Add other paths as needed
]

delete_files_and_folders(paths_to_delete)
