import requests
import json
import logging
import tool_constants as tc
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
logging.getLogger("urllib3").setLevel(logging.WARNING)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')



SERVER_URL = tc.server_url
#SERVER_URL = "http://gandalf.polito.it:8001"
BASE_URL = SERVER_URL
SYNC_DIR = tc.sync_folder #"sync"
SYNC_DIR_DONE=tc.done_sync_folder #"done_sync"
REQUEST_DIR =  tc.request_database_location#"request"
RESPONSE_DIR = tc.response_database_location#"response"
UPLOADED_RESPONSES_LIST_PATH=tc.uploaded_response_list_PATH
STR_FILTER_REQUEST = "Req_"
STR_FILTER_RESPONSE = "response_"

def list_requests():
    try:
        response = requests.post(f"{BASE_URL}/list_requests")
        response.raise_for_status()
        data = response.json()
        logging.info("List of requests retrieved successfully.")
        request_list = data.get("request_list", [])
        return request_list
    except requests.RequestException as e:
        logging.error(f"Failed to retrieve list of requests: {e}")
        return []

def list_pending_requests():
    try:
        response = requests.post(f"{BASE_URL}/list_pending_request")
        response.raise_for_status()
        data = response.json()
        #logging.info("List of pending requests retrieved successfully.")
        return data.get("list_pending", [])
    except requests.RequestException as e:
        logging.error(f"Failed to retrieve list of pending requests: {e}")
        return []

def get_request(req_name):
    try:
        payload = {"req_name": req_name}
        response = requests.post(f"{BASE_URL}/get_request", json=payload)
        response.raise_for_status()
        data = response.json()
        if data["valid"]:
            #logging.info(f"Request '{req_name}' retrieved and is valid JSON.")
            return data["data"]
        else:
            logging.warning(f"Request '{req_name}' is not a valid JSON.")
            return None
    except requests.RequestException as e:
        logging.error(f"Failed to retrieve request '{req_name}': {e}")
        return None

def push_response(resp_name, resp_data):
    try:
        payload = {
            "resp_name": resp_name,
            "resp_data": resp_data
        }
        response = requests.post(f"{BASE_URL}/push_response", json=payload)
        response.raise_for_status()
        data = response.json()
        if data["result"] == "success":
            logging.info(f"Response '{resp_name}' successfully pushed to server.")
            return True
        else:
            logging.error(f"Failed to push response '{resp_name}' to server.")
            return False
    except requests.RequestException as e:
        logging.error(f"Failed to push response '{resp_name}': {e}")
        return False
    
def push_requests(already_loaded=[], filter_grater=None):
    request_list = []
    request_names = list_pending_requests()
    
    
    for index, req_name in enumerate(request_names):
        n = int(req_name.split("x")[1].split(".")[0])
        #and req_name not in already_loaded:
        if filter_grater != None and filter_grater < n :
            data = get_request(req_name)
            request_list.append(data)
    
    #print(os.listdir(SYNC_DIR))
    #for file in os.listdir(SYNC_DIR):
    #    if file.startswith(STR_FILTER_REQUEST):
    #        file_path = os.path.join( SYNC_DIR, file)
    #        with open(file_path, 'r') as f:
    #            req = json.load(f)
    #        request_list = request_list + [req]
    #        request_names = request_names + [file]
    return request_list, request_names

def generate_response(data, req_name):
    resp_name = STR_FILTER_RESPONSE + req_name
    resp_path_sync = SYNC_DIR + "/" + resp_name
    resp_path_resp = RESPONSE_DIR + "/" + resp_name
    with open(resp_path_sync, 'w') as f:
        json.dump(data, f)
    with open(resp_path_resp, 'w') as f:
        json.dump(data, f)
    #print( resp_name)
    push_response( resp_name, data)

if __name__ == "__main__":
    list_requests()
    list_pending_requests()
    
    example_request_name = "Req_example.json"
    get_request(example_request_name)
    
    example_response_name = "response_Req_example.json"
    example_response_data = {
        "status": "completed",
        "result": "example result data"
    }
    push_response(example_response_name, example_response_data)
