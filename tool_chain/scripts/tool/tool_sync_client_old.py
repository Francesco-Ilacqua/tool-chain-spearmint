import os
import json
import logging
import requests
import shutil
import time
import tool_constants as tc
import fx_utils as fx

# Configuration of variables
SERVER_URL = tc.server_url
SERVER_URL = "http://gandalf.polito.it:8001"
SYNC_DIR = tc.sync_folder #"sync"
SYNC_DIR_DONE=tc.done_sync_folder #"done_sync"
REQUEST_DIR =  tc.request_database_location#"request"
RESPONSE_DIR = tc.response_database_location#"response"
UPLOADED_RESPONSES_LIST_PATH=tc.uploaded_response_list_PATH
STR_FILTER_REQUEST = "Req_"
STR_FILTER_RESPONSE = "response_"

directories = [SYNC_DIR, SYNC_DIR_DONE, REQUEST_DIR, RESPONSE_DIR]

uploaded_reponse_list = []

for directory in directories:
    if not os.path.exists(directory):
        try:
            os.makedirs(directory)
            print(f"Directory '{directory}' created.")
        except OSError as e:
            print(f"Error creating directory '{directory}': {e}")
    else:
        print(f"Directory '{directory}' already exists.")

uploaded_responses=[]
temp = fx.read_json(UPLOADED_RESPONSES_LIST_PATH)
if temp != None:
    uploaded_responses = temp
    logging.info(f"already {len(temp)} responses are uploaded")
    #time.sleep(10)
else:
    uploaded_responses = []

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

logging.getLogger("urllib3").setLevel(logging.WARNING)


def is_valid_json(file_path):
    """Check if the file is a valid JSON."""
    try:
        with open(file_path, 'r') as f:
            json.load(f)
        return True
    except (ValueError, json.JSONDecodeError):
        logging.error(f"Invalid JSON file: {file_path}")
        return False

def download_requests():
    """Download request files from the server **from pending_files** ."""
    file_in_sync = os.listdir(SYNC_DIR)
    try:
        response = requests.get(f"{SERVER_URL}/pending_files")
        if response.status_code == 200:
            files = response.json()
            for file_name in files:
                if file_name.startswith(STR_FILTER_REQUEST) and (not ( file_name in file_in_sync )):
                    file_url = f"{SERVER_URL}/download/{file_name}"
                    download_file(file_url, file_name)
        else:
            logging.error(f"Error requesting files: {response.status_code}")
    except Exception as e:
        logging.error(f"Error downloading requests: {e}")

def download_file(file_url, file_name):
    """Download and save a file from the server's 'sync' folder."""
    try:
        response = requests.get(file_url)
        if response.status_code == 200:
            file_path = os.path.join(SYNC_DIR, file_name)
            with open(file_path, 'wb') as f:
                f.write(response.content)
            if is_valid_json(file_path):
                logging.info(f"Downloaded file: {file_name}")
            else:
                logging.info("Good JSON downloaded: {file_name}")
                os.remove(file_path)
        else:
            logging.error(f"Error downloading file: {response.status_code}")
    except Exception as e:
        logging.error(f"Error downloading file: {e}")

def process_requests():
    """Process downloaded requests and generate a response."""
    for file_name in os.listdir(SYNC_DIR):
        if file_name.startswith(STR_FILTER_REQUEST):
            file_path = os.path.join(SYNC_DIR, file_name)
            if is_valid_json(file_path):
                shutil.copy(file_path, os.path.join(REQUEST_DIR, file_name))
                # generate_response(file_name)

def check_new_responses():
    """Check for new responses in the 'response' folder, copy them to 'sync' and upload them to the server."""
    for file_name in os.listdir(RESPONSE_DIR):
        # Verify that the file starts with the 'response_' prefix to consider it a valid response
        if file_name not in uploaded_responses:
            if file_name.startswith(STR_FILTER_RESPONSE):
                response_file_path = os.path.join(RESPONSE_DIR, file_name)
                sync_file_path = os.path.join(SYNC_DIR, file_name)
                if not is_valid_json(response_file_path):
                    time.sleep(1)
                    if not is_valid_json(response_file_path):
                        logging.warning(f"skipped file : {response_file_path}")
                        continue

                # Check if the file has already been copied to sync
                if (not os.path.exists(sync_file_path)) and (is_valid_json(sync_file_path)) and (sync_file_path not in uploaded_reponse_list):
                    try:
                        # Copy the file to the sync folder
                        shutil.copy(response_file_path, sync_file_path)
                        logging.info(f"Response file copied to sync: {file_name}")
                        
                        # Upload the file to the server
                        upload_file(sync_file_path, file_name)
                        uploaded_reponse_list.append(sync_file_path)
                    except Exception as e:
                        logging.error(f"Error copying or uploading file: {e}")


def generate_response_mock(file_name):
    """Generate a mock JSON response."""
    try:
        response_data = {
            "response": f"Processed {file_name}",
            "status": "success"
        }
        response_file_name = STR_FILTER_RESPONSE + file_name
        response_file_path = os.path.join(RESPONSE_DIR, response_file_name)

        with open(response_file_path, 'w') as f:
            json.dump(response_data, f, indent=4)
        logging.info(f"Generated response: {response_file_name}")

        # Copy the response to the sync folder to send it to the server
        shutil.copy(response_file_path, os.path.join(SYNC_DIR, response_file_name))
        logging.info(f"Response copied to sync: {response_file_name}")
    except Exception as e:
        logging.error(f"Error generating response: {e}")

def upload_responses():
    RETRY_COUNT = 3
    RETRY_DELAY = 1
    """Upload generated responses from the client to the server's sync folder."""
    for file_name in os.listdir(SYNC_DIR):
        if file_name.startswith(STR_FILTER_RESPONSE):
            file_path = os.path.join(SYNC_DIR, file_name)
            if file_name not in uploaded_responses:
                if is_valid_json(file_path):
                    success = False
                    for attempt in range(RETRY_COUNT):
                        try:
                            upload_file(file_path, file_name)
                            success = True
                            uploaded_responses.append(file_name)
                            fx.write_json(uploaded_responses, UPLOADED_RESPONSES_LIST_PATH)
                            break
                        except Exception as e:
                            logging.error(f"Failed to upload {file_name} on attempt {attempt + 1}: {e}")
                            if attempt < RETRY_COUNT - 1:
                                time.sleep(RETRY_DELAY)
                    if not success:
                        logging.error(f"Failed to upload {file_name} after {RETRY_COUNT} attempts.")
                else:
                    logging.error(f"Invalid JSON: {file_path}")

def upload_file(file_path, file_name):
    """Upload a file to the server's 'sync' folder."""
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (file_name, f)}
            response = requests.post(f"{SERVER_URL}/upload", files=files)
            if response.status_code == 200:
                logging.info(f"File successfully uploaded: {file_name}")
            else:
                logging.error(f"Error uploading file: {response.status_code}")
    except Exception as e:
        logging.error(f"Error uploading file: {e}")
        pass

def clean_sync(move_to_done=True):
    for file in os.listdir(SYNC_DIR):
        if file.startswith(STR_FILTER_REQUEST):
            resp = STR_FILTER_RESPONSE + file
            if os.path.exists(resp):
                if move_to_done:
                    shutil.copy(SYNC_DIR+"/"+file, SYNC_DIR_DONE+"/"+file)
                    shutil.copy(SYNC_DIR+"/"+resp, SYNC_DIR_DONE+"/"+resp)
                else:
                    os.remove(file)
                    os.remove(resp)
                    logging.info(f"Deleted request and response pair: {file}, {resp}")

def push_requests():
    refresh()
    request_list = []
    request_names = []
    #print(os.listdir(SYNC_DIR))
    for file in os.listdir(SYNC_DIR):
        if file.startswith(STR_FILTER_REQUEST):
            file_path = os.path.join( SYNC_DIR, file)
            with open(file_path, 'r') as f:
                req = json.load(f)
            request_list = request_list + [req]
            request_names = request_names + [file]
    return request_list, request_names

def generate_response(data, req_name):
    #refresh()
    #print(data)
    resp_name = STR_FILTER_RESPONSE + req_name
    resp_path_sync = SYNC_DIR + "/" + resp_name
    resp_path_resp = RESPONSE_DIR + "/" + resp_name
    with open(resp_path_sync, 'w') as f:
        json.dump(data, f)
    with open(resp_path_resp, 'w') as f:
        json.dump(data, f)
    upload_file(resp_path_sync, resp_name)
    #refresh()
    
def refresh():
    download_requests()  # Download requests from the server
    process_requests()   # Process requests and generate responses
    check_new_responses()
    #upload_responses()   # Upload responses to the server
    clean_sync(True)

def main():
    # Create directories if they don't exist
    for folder in [SYNC_DIR, REQUEST_DIR, RESPONSE_DIR]:
        if not os.path.exists(folder):
            os.makedirs(folder)

    while True:
        refresh()
        time.sleep(2)  # Wait before the next iteration

def empty_folder(folder_path):
    """Remove all files and subdirectories from the specified folder."""
    try:
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)  # Remove file or symbolic link
                logging.info(f"File removed: {file_path}")
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)  # Remove directory and its contents
                logging.info(f"Directory removed: {file_path}")
        logging.info(f"Folder '{folder_path}' emptied successfully.")
    except Exception as e:
        logging.error(f"Error emptying folder '{folder_path}': {e}")

#empty_folder(SYNC_DIR)
if __name__ == "__main__":
    main()
