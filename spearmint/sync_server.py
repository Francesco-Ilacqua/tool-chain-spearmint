from flask import Flask, request, jsonify, send_file
import os
import time
import json
import logging

import data_merger as dm

########################
## DECLARING CONSTANTS##
########################
debug = False

if not debug:
    REQUEST_DIR = "/home/ilacqua/tool_chain/request"
    RESPONSE_DIR = "/home/ilacqua/tool_chain/response"
    SYNC_DIR = "/home/ilacqua/tool_chain/sync"
    DONE_SYNC_DIR = "/home/ilacqua/tool_chain/done_sync"
    PORT = 8001
else:
    REQUEST_DIR = "request"
    RESPONSE_DIR = "response"
    SYNC_DIR = "sync"
    DONE_SYNC_DIR = "done_sync"
    PORT = 8001

STR_FILTER_RESPONSE = "response_"
STR_FILTER_REQUEST = "Req_"

dir_list= [ REQUEST_DIR, RESPONSE_DIR]
for directory in dir_list:
    if not os.path.isdir(directory):
        os.mkdir(directory)

# Setup logging
logging.basicConfig(level=logging.DEBUG if debug else logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# init flask
app = Flask(__name__)

@app.route('/list_requests', methods=['POST'])
def receive_data():
    try:
        list_files = os.listdir(REQUEST_DIR)
        list_req = [item for item in list_files if item.startswith(STR_FILTER_REQUEST)]
        response_data = {"request_list": list_req}
        logging.info(f"List of requests successfully retrieved. Found : {len(list_req)}")
        return jsonify(response_data), 200
    except Exception as e:
        logging.error(f"Error retrieving list of requests: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/list_pending_request', methods=['POST'])
def list_pending_request_():
    try:
        list_files = os.listdir(REQUEST_DIR)
        list_pending = []
        for item in list_files:
            if item.startswith(STR_FILTER_REQUEST):
                resp_name = STR_FILTER_RESPONSE + item
                if not os.path.exists(os.path.join(RESPONSE_DIR, resp_name)):
                    list_pending.append(item)
        response_data = {"list_pending": list_pending}
        logging.info(f"List of pending requests successfully retrieved. Pending:{list_pending}")
        return jsonify(response_data), 200
    except Exception as e:
        logging.error(f"Error retrieving list of pending requests: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/get_request', methods=['POST'])
def get_request():
    try:
        data = request.json
        req = data.get("req_name")
        if not req:
            logging.warning("Missing 'req_name' in request.")
            return jsonify({"error": "Missing required parameter 'req_name'"}), 400

        req_path = os.path.join(REQUEST_DIR, req)
        valid, content = is_valid_json(req_path)

        response = {"valid": valid, "data": content}
        logging.info(f"Request '{req}' successfully retrieved with valid JSON: {valid}.")
        return jsonify(response), 200
    except Exception as e:
        logging.error(f"Error retrieving request '{data.get('req_name', 'unknown')}': {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/push_response', methods=['POST'])
def push_response():
    try:
        data = request.json
        resp_name = data.get("resp_name")
        resp_data = data.get("resp_data")

        if not resp_name or resp_data is None:
            logging.warning("Missing 'resp_name' or 'resp_data' in push_response request.")
            return jsonify({"error": "Missing required parameters 'resp_name' or 'resp_data'"}), 400

        resp_path = os.path.join(RESPONSE_DIR, resp_name)
        result = write_json(resp_data, resp_path)

        if result:
            logging.info(f"Response '{resp_name}' successfully written.")
            return jsonify({"result": "success"}), 200
        else:
            logging.error(f"Failed to write response '{resp_name}'.")
            return jsonify({"error": "Failed to write JSON data"}), 500
    except Exception as e:
        logging.error(f"Error pushing response '{data.get('resp_name', 'unknown')}': {e}")
        return jsonify({"error": "Internal server error"}), 500
    
@app.route('/get_all_data', methods=['POST'])
def get_all_data():
    try:
        data = request.json
        #here
        result= "ok"
        logging.info(result)
        file_path = dm.main_slave(force=data.get("force", None), acc_name=data.get("acc_name", "any"))
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        logging.error(f"Error: {e}")
        return jsonify({"error": "Internal server error"}), 500

def is_valid_json(file_path, retries=3, delay=1):
    """Check if the file content is a valid JSON, with up to 3 retries.
    Returns a tuple: (is_valid, content)."""
    attempt = 0
    while attempt < retries:
        try:
            with open(file_path, 'r') as f:
                content = json.load(f)
            logging.debug(f"Valid JSON found in file '{file_path}' on attempt {attempt + 1}.")
            return True, content
        except (ValueError, json.JSONDecodeError) as e:
            logging.warning(f"Attempt {attempt + 1}: Invalid JSON in file '{file_path}': {e}")
            attempt += 1
            time.sleep(delay)
    logging.error(f"File '{file_path}' is not a valid JSON after {retries} attempts.")
    return False, None

def write_json(data, filename):
    try:
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
        logging.debug(f"Data successfully written to '{filename}'.")
        return True
    except (IOError, TypeError) as e:
        logging.error(f"An error occurred while writing to the file '{filename}': {e}")
        return False

if __name__ == '__main__':
    logging.info(f"Starting Flask server on port {PORT}.")
    app.run(host='0.0.0.0', port=PORT)
