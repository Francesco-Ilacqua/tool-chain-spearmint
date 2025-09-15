import os
import json
import time
import logging  # Import del modulo logging
from shutil import copyfile
from datetime import datetime
import tool_constants as c
from fx_utils import *


# Configurazione del logging
logging.basicConfig(level=logging.INFO,  # Set the log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
                    format='%(asctime)s-tex-%(levelname)s-%(message)s',  # Log format
                    handlers=[
                        logging.FileHandler("script.log"),  # Log file
                        logging.StreamHandler()  # Log on console
                    ])

database_file = c.input_database_location  # Change the path if necessary
cache_folder = c.cache_database_location   # cache database location
response_folder = c.response_database_location  # Change the path if necessary
response_folder = c.sync_folder
request_list= []
response_list = []
json_data = []

def read_database(database_file):
    global json_data
    while True:
        try:
            with open(database_file, 'r') as file:
                json_data = json.load(file)
            logging.info(f"Database file '{database_file}' read successfully.")
            break
        except FileNotFoundError:
            logging.error(f"File '{database_file}' not found.")
        except json.JSONDecodeError:
            logging.error(f"File '{database_file}' contains invalid JSON.")
        except Exception as e:
            logging.error(f"Generic error while reading file '{database_file}': {str(e)}")
        #time.sleep(1)
        
def response_database(database, database_path):
    try:
        with open(database_path, "w") as file:
            json.dump(database, file)
        logging.info(f"Response saved to '{database_path}'")
    except Exception as e:
        logging.error(f"Error saving response to '{database_path}': {e}")
  
def create_empty_file(file_name):
    try:
        with open(file_name, 'w'):
            pass  # The 'pass' statement means do nothing
        logging.info(f"Empty file '{file_name}' created successfully.")
    except Exception as e:
        logging.error(f"An error occurred while creating the file '{file_name}': {e}")
  
def is_good_element(element):
    check = True
    if "catapult_report" not in element:
        check = False
    if "DC_ext_report" not in element:
        check = False
    if "innovus_report" not in element:
        check = False
    return check

def process_requests(database, requests_folder, load_db):
    global response_list, request_list
    request = {}
    
    if not os.path.exists(response_folder):
        os.makedirs(response_folder)
        logging.info(f"Created folder: {response_folder}")
    
    for filename in os.listdir(requests_folder):
        if filename.endswith(".json") and filename.startswith("Req_"):
            logging.info(f"Processing request file: {filename}")
            with open(os.path.join(requests_folder, filename), 'r') as req_file:
                request = json.load(req_file)
                req_min = extract_base_dict(request)
            wanted_db = generate_db_name_cache(req_min)
            wanted_db_path = f"{c.cache_database_location}/{wanted_db}.json"
            logging.debug(f"Cache lookup: {wanted_db_path}")

            if check_file_exists(wanted_db_path):
                logging.debug(f"Cache lookup result {check_file_exists(wanted_db_path)}")
                data = read_json(wanted_db_path)
                if data:
                    logging.info(f"Data acquired from cache for request: {filename}")
                    response_database(data, os.path.join(response_folder, "response_" + filename))
                    move_file(os.path.join(requests_folder, filename), os.path.join(c.request_done_database_location, filename))
                    copy_file(wanted_db_path, os.path.join(response_folder, "response_" + filename))
                    response_list.append("response_" + filename)
                    response_list = list(set(response_list))
                    continue
            if load_db:
                logging.info(f"Need to evaluate request: {filename}")
                file_already_in_loaded=check_file_exists(os.path.join(c.loadaded_database_location, filename))
                file_already_copied= filename in request_list
                logging.info(f" loaded:{file_already_in_loaded}, in_list:{file_already_copied}") 
                if not ((  file_already_in_loaded ) or request_list):
                    logging.info(f"Need to evaluate request (copied file): {filename}") 
                    request_list= request_list + [ filename ]
                    copy_file(os.path.join(requests_folder, filename), os.path.join(c.new_database_location, filename))

def extract_base_dict(input_dict):
    base_dict = {}
    for key, value in input_dict.items():
        try:
            if key == "tool_chain":
                pass
            elif "_report" in key:
                pass
            else:
                base_dict[key] = value
        except Exception as e:
            logging.error(f"Error in generating base dict: {e}")
    return base_dict
        
def is_data_ok(data_dict):
    try:
        # Definisce gli elementi da testare in un dizionario
        items_to_test = {
            "catapult_report.main.area": data_dict.get("catapult_report", {}).get("main", {}).get("area", None),
            "catapult_report.main.latency.en_quant_tb_0": data_dict.get("catapult_report", {}).get("main", {}).get("latency", {}).get("en_quant_tb_0", None),
            "catapult_report.main.latency.en_quant_tb_1": data_dict.get("catapult_report", {}).get("main", {}).get("latency", {}).get("en_quant_tb_1", None),
            "DC_ext_report.power.total": data_dict.get("DC_ext_report", {}).get("power", {}).get("total", None),
            "innovus_report.power.total": data_dict.get("innovus_report", {}).get("power", {}).get("total", None),
            "innovus_report.Area": data_dict.get("innovus_report", {}).get("Area", None)
        }
        
        # Itera sugli elementi nel dizionario
        for key, item in items_to_test.items():
            if item is None:
                logging.error(f"Validation error: The item at '{key}' is None")
                return False, key
            elif isinstance(item, (int, float)):
                continue
    except Exception as e:
        logging.error(f"Unexpected error in data validation: {e}")
        return False, None
    
    return True, None
    
def generate_cache_file(input_file, output_dir=c.cache_database_location, dict_data=None):
    error=False
    msg={}
    if dict_data is not None:
        temp_data = dict_data
    else:
        temp_data = read_json(input_file)

    if isinstance(temp_data, dict):
        temp_base_data = extract_base_dict(temp_data)
        new_file_name = hash_complex_data(temp_base_data)
        data_ok, voice =  is_data_ok(temp_data)
        if data_ok:
            write_json(temp_data, f"{output_dir}/{new_file_name}.json")
            logging.info(f"Cache file generated: {new_file_name}.json")
        else:
            error=True
            bad_tool = voice.split(".")[0]
            if bad_tool.endswith("_report"):
                bad_tool = bad_tool[:-len("_report")]
            msg= { "text" :"data from dict, bad data", "voice" : voice, "tool":bad_tool}
            logging.warning(f"Data validation failed for: {new_file_name}.json")
    elif isinstance(temp_data, (list, set)):
        for item in temp_data:
            temp_base_data = extract_base_dict(item)
            new_file_name = hash_complex_data(temp_base_data)
            data_ok, voice = is_data_ok(item)
            if data_ok:
                write_json(item, f"{output_dir}/{new_file_name}.json")
                logging.info(f"Cache file generated for list item: {new_file_name}.json")
            else:
                bad_tool = voice.split(".")[0]  # gets the voice ex "tool_report"
                # bad_tool = bad_tool.removesuffix("_report")
                if bad_tool.endswith("_report"):
                    bad_tool = bad_tool[:-len("_report")]
                msg= { "text" :"data from dict, bad data", "voice" : voice, "tool":bad_tool}
    else:
        logging.error("Unsupported data type for caching.")
    # print(error, msg)
    return error, msg

def generate_db_name_cache(input_db):
    data = extract_base_dict(input_db)
    return hash_complex_data(data)
        
def generate_cache_for_directory(input_dir, output_dir):
    for file_name in os.listdir(input_dir):
        file_path = os.path.join(input_dir, file_name)
        if os.path.isfile(file_path) and file_name.endswith('.json') and file_name != "list.json":
            generate_cache_file(file_path, output_dir)

def remove_faulty_cache():
    for file_name in os.listdir(cache_folder):
        full_path = os.path.join(cache_folder, file_name)
        if os.path.isfile(full_path):
            data = read_json(full_path)
            data_ok, voice = is_data_ok(data)
            if not data_ok:
                logging.info(f"Removing faulty cache file: {full_path}")
                os.remove(full_path)

def main():
    read_database(database_file)
 
def loop():
    current_date_time = datetime.now()
    logging.info(f"Running loop at: {current_date_time}")
    read_database(database_file)
    process_requests(json_data, c.request_database_location, True)
    process_requests(json_data, c.loadaded_database_location, False)
    #process_requests(json_data, c.loadaded_database_location, True)

if __name__ == "__main__":
    remove_faulty_cache()
    main()
    while True:
        loop()
        time.sleep(10)
