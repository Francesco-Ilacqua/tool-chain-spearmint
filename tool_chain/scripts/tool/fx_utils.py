import json
import hashlib
import logging
import shutil
import os

# Configurazione di base
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S',
                    handlers=[
                        logging.FileHandler("debug.log"),
                        logging.StreamHandler()
                    ])

# Ottenere un logger
logger = logging.getLogger('example_logger')

def logger_examples():
    # Logging di vari messaggi
    logger.debug('This is a debug message')
    logger.info('This is an info message')
    logger.warning('This is a warning message')
    logger.error('This is an error message')
    logger.critical('This is a critical message')
    # Logging di un'eccezione
    try:
        1 / 0
    except ZeroDivisionError:
        logger.exception('An exception occurred')



def write_json(data, filename):
    """
    Write data to a JSON file.

    Parameters:
    data (dict): The data to be written to the JSON file.
    filename (str): The name of the JSON file to write to.

    Returns:
    bool: True if the data was successfully written, False otherwise.

    Exceptions:
    Raises an IOError if the file cannot be opened or written to.
    Raises a TypeError if the data is not serializable to JSON.
    """
    try:
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
        return True
    except (IOError, TypeError) as e:
        print(f"An error occurred while writing to the file: {e}")
        return False
    
def read_json(filename):
    """
    Read data from a JSON file.

    Parameters:
    filename (str): The name of the JSON file to read from.

    Returns:
    dict or None: The data read from the JSON file, or None if an error occurred.

    Exceptions:
    Raises an IOError if the file cannot be opened.
    Raises a json.JSONDecodeError if the file contains invalid JSON.
    """
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
        return data
    except (IOError, json.JSONDecodeError) as e:
        print(f"An error occurred while reading from the file: {e}")
        return None
    
def hash_complex_data(data):
    """
    Calculate the SHA-256 hash of complex data by serializing it into a JSON string.

    Parameters:
    data (dict): The complex data to be hashed, which can include mutable data types like lists or dictionaries.

    Returns:
    str: The SHA-256 hash in hexadecimal format of the serialized data.
    """
    # Serialize the complex data into a JSON string
    data_string = json.dumps(data, sort_keys=True)
    # Create a SHA-256 hash object
    hasher = hashlib.sha256()
    # Update the hash with the JSON string
    hasher.update(data_string.encode('utf-8'))
    # Return the hash in hexadecimal format
    return hasher.hexdigest()

def check_file_exists(file_path):
    """
    Checks if a file exists at the given file path.

    Parameters:
    file_path (str): The path to the file to check.

    Returns:
    bool: True if the file exists, False otherwise.
    """
    return os.path.isfile(file_path)

def move_file(source, destination):
    """
    Moves a file from the source path to the destination path.

    Parameters:
    source (str): The path to the source file to be moved.
    destination (str): The path where the file should be moved to.

    Notes:
    - If the destination file exists, it will be overwritten.
    - If the destination directory does not exist, it will be created.
    - Raises a FileNotFoundError if the source file does not exist.
    - Raises an IOError if the moving process fails.

    Returns:
    None
    """
    if not os.path.isfile(source):
        raise FileNotFoundError(f"The source file '{source}' does not exist.")
    
    destination_dir = os.path.dirname(destination)
    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)
    
    shutil.move(source, destination)

def copy_file(source, destination):
    """
    Copies a file from the source path to the destination path.

    Parameters:
    source (str): The path to the source file to be copied.
    destination (str): The path where the file should be copied to.

    Notes:
    - If the destination file exists, it will be overwritten.
    - If the destination directory does not exist, it will be created.
    - Raises a FileNotFoundError if the source file does not exist.
    - Raises an IOError if the copying process fails.

    Returns:
    None
    """
    if not os.path.isfile(source):
        raise FileNotFoundError(f"The source file '{source}' does not exist.")
    
    destination_dir = os.path.dirname(destination)
    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)
    
    shutil.copy2(source, destination)