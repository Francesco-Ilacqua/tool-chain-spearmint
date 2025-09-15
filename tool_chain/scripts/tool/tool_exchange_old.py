import os
import json
import time
import tool_constants as c
from shutil import copyfile
from datetime import datetime
from fx_utils import *

database_file = c.input_database_location  # Change the path if necessary
#requests_folder = c.request_database_location  # Change the path if necessary
cache_folder = c.cache_database_location        # cache database location
response_folder = c.response_database_location  # Change the path if necessary

response_folder = c.sync_folder

response_list = []

json_data = []

def read_database(database_file):
    global json_data
    while True:
        try:
            with open(database_file, 'r') as file:
                json_data = json.load(file)
            # Se il file è stato letto con successo, esci dal loop
            break
        except FileNotFoundError:
            print(f": Il file '{database_file}' non è stato trovato.")
        except json.JSONDecodeError:
            print(f"Errore: Il file '{database_file}' non contiene dati JSON validi.")
        except Exception as e:
            print(f"Errore generico durante la lettura del file '{database_file}': {str(e)}")
        # Aspetta 1 secondo prima di riprovare
        time.sleep(1)
        
def response_database( database, database_path ):
    #print( database_path )
    with open(database_path, "w") as file:
        json.dump(database, file)
  
def create_empty_file(file_name):
    try:
        with open(file_name, 'w') as file:
            pass  # The 'pass' statement means do nothing
        #print(f"Empty file '{file_name}' created successfully!")
    except Exception as e:
        print(f"An error occurred while creating the file: {e}")
  
def is_good_element( element ):
    check = True
    if "catapult_report" not in element:
        check = False
    if "DC_ext_report" not in element:
        check = False
    if "innovus_report" not in element:
        check = False
    return check


def process_requests(database, requests_folder, load_db ):
    
    global response_list
    request = {}
    equal = 1
    # Create 'response' folder if it doesn't exist
    if not os.path.exists(response_folder):
        os.makedirs(response_folder)
    # Iterate through all files in the requests folder
    #print(f"{requests_folder}")
    for filename in os.listdir(requests_folder):
        if filename.endswith(".json") and filename.startswith("Req_"):
            print(filename)
            #req_number = filename.split("_")[1].split(".")[0]  # Get request number
            # Read request file
            with open(os.path.join(requests_folder, filename), 'r') as req_file:
                request = json.load(req_file)
                # check cache 
                req_min = extract_base_dict(request)
            wanted_db = generate_db_name_cache( req_min )
            wanted_db_path = f"{c.cache_database_location}/{wanted_db}.json"
            print( f"{wanted_db_path} \n {filename}" )
            print( check_file_exists( wanted_db_path ) )
            if check_file_exists( wanted_db_path ):
                data = read_json( wanted_db_path )
                if data != None:
                    #print(data)
                    print( f"data acquired from cache : {filename}")
                    response_database( data, response_folder+"/response_"+ filename )
                    move_file( f"{requests_folder}/{filename}", f"{c.request_done_database_location}/{filename}")
                    copy_file( wanted_db_path, response_folder+"/response_"+ filename  )
                    response_list.append( "response_"+ filename )
                    response_list = list(set(response_list))
                    continue
            elif load_db:
                print(f"need to evaluate : {filename}")
                move_file( f"{requests_folder}/{filename}", f"{c.new_database_location}/{filename}")
            
            ## Check if request dictionary is in the database, obsolete 
            #for element in json_data:
            #    equal = 1
            #    for key, value in request.items():
            #        if key in [ "main", "catapult", "DC_ext", "innovus" ]:
            #            for key_, value_ in request[key].items():
            #                if key_ in element[key]:
            #                    if element[key][key_] != request[key][key_]:
            #                        equal = 0
            #    el_status = element["tool_chain"]["status"]
            #    if equal == 1 and ( el_status == "end" or ( 'error' in el_status )):
            #        if not is_good_element(element):
            #            print("errore db")
            #            print(element)
            #            create_empty_file("error_db_status")
            #            time.sleep(5)
            #            return
            #        response_database( element, response_folder+"/response_"+ filename )
            #        response_list.append( "response_"+ filename )
            #        response_list = list(set(response_list))
     
def extract_base_dict( input_dict:dict ):
    base_dict = {}
    #print(input_dict)
    for key, value in input_dict.items():
        try:
            if key == "tool_chain":
                pass
            elif "_report" in key:
                pass
            else:
                base_dict[key] = value
        except exception as e:
            logging.error( f"error in generating base dict {e}")
    #print(base_dict)
    return base_dict
        
def is_data_ok( data_dict ):
    
    try:
        item_to_test = [
            # catapult
            data_dict["catapult_report"]["main"]["area"],
            data_dict["catapult_report"]["main"]["latency"]["en_quant_tb_0"],
            data_dict["catapult_report"]["main"]["latency"]["en_quant_tb_1"],
            # DC_ext
            data_dict["DC_ext_report"]["power"]["total"],
            # innovus
            data_dict["innovus_report"]["power"]["total"],
            data_dict["innovus_report"]["Area"]
        ]
    
        for item in item_to_test:
            if item is None:
                return False
            elif isinstance(item, (int, float)):
                continue
            # return true
    except Exception as e:
        logger.error(f"Error data type : {e}")
        return False
    
    return True
    
     
def generate_cache_file( input_file, output_dir=c.cache_database_location, dict_data=None):
    """
    Generates cache files from input data stored in a JSON file.

    Reads the JSON data from `input_file`, extracts base data, computes a unique filename 
    based on the hash of the data, and writes the data as JSON files to `output_dir`.

    Parameters:
    input_file (str): Path to the input JSON file.
    output_dir (str): Directory where the cache JSON files will be saved.

    Notes:
    - Supports both dictionary and list formats for the input JSON data.
    - For dictionaries, extracts base data and computes a filename based on the hash of the entire data structure.
    - For lists, computes separate cache files for each item in the list based on its hash.
    - Skips caching if `is_data_ok()` returns False for any item or the entire dataset.
    - Logs an error if the input data type is unsupported.

    Returns:
    None
    """
    # checks if data is forwarded without the instruction
    if dict_data != None:
        temp_data = dict_data
        #logger.info(dict_data, "dict data")
    else:
        temp_data = read_json(input_file)
        #logger.info(temp_data, "file data")
    if type(temp_data) == dict:
        temp_base_data = extract_base_dict(temp_data)
        new_file_name = hash_complex_data(temp_base_data)
        print( f"{temp_base_data} : {new_file_name}")
        if is_data_ok(temp_data):
            write_json( temp_data, f"{output_dir}/{new_file_name}.json")
        else:
            write_json( temp_data, f"{output_dir}/{new_file_name}.json")
            pass
            #delete file ?
    elif type(temp_data) == list or type(temp_data) == set:
        for item in temp_data:
            #print(temp_data)
            temp_base_data = extract_base_dict(item)
            new_file_name = hash_complex_data(temp_base_data)
            if is_data_ok(item):
                write_json( item, f"{output_dir}/{new_file_name}.json")
            else:
                pass
                #may delete if all faulty
    else:
        logger.error("trying to cache a bad file type")

def generate_db_name_cache( input_db:dict ):
    data = extract_base_dict(input_db)
    return hash_complex_data(data)
        

def generate_cache_for_directory(input_dir, output_dir):
    """
    Generates cache files for all JSON files in the input directory.

    Iterates through all files in `input_dir`, applying `generate_cache_file`
    to each file, and saves the cache files in `output_dir`.

    Parameters:
    input_dir (str): Path to the directory containing input JSON files.
    output_dir (str): Directory where the cache JSON files will be saved.

    Returns:
    None
    """
    # Itera attraverso tutti i file nella cartella di input
    for file_name in os.listdir(input_dir):
        file_path = os.path.join(input_dir, file_name)
        
        # Verifica se il file è un file e ha estensione .json
        if os.path.isfile(file_path) and file_name.endswith('.json') and file_name != "list.json":
            generate_cache_file(file_path, output_dir, dict_data = None)
    
def remove_faulty_cache():
    """
    used to remove bad cache files
    cache_folder -> contains cache files
    """   
    for file_name in os.listdir(cache_folder):
        full_path = os.path.join(cache_folder, file_name)
        if os.path.isfile(full_path):
            #print(f"Found file: {file_name}")
            # You can perform other operations here with the file
            data = read_json(full_path)
            bad_flag = not(is_data_ok(data))
            if bad_flag:
                logging.info( f"file : {full_path} : bad dict : data: \n {data}")
                os.remove(full_path)
            #exit()

def main():
    # Read the database
    read_database(database_file)
 
def loop():
    #os.system("clear")
    current_date_time = datetime.now()
    #formatted_date_time = current_date_time.strftime("%Y-%m-%d %H:%M:%S")
    #print("Current date and time:", formatted_date_time)
 
    read_database(database_file)
    #print("running...")
    # Process the requests
    process_requests(json_data, c.request_database_location, True )
    process_requests(json_data, c.loadaded_database_location, False )
    # saves the list.json containing the response list
    #response_database( response_list, response_folder+"/list.json" )
    

if __name__ == "__main__":
    #generate_cache_file( "../tables/database_old.json", "../tables/cache" )
    #generate_cache_file( "../tables/tt/buffer.json", "../tables/cache" )
    #generate_cache_for_directory( "scripts/tables/response", "scripts/tables/cache"  )
    #data = read_json("/home/thesis/francesco.ilacqua/2_table_man/scripts/tables/response/response_Req_2024-05-13-15-23-04x47.json")
    #generate_cache_file( "/home/thesis/francesco.ilacqua/2_table_man/scripts/tables/cache/8980ad28ba979874a08f2d81b6c823586452defea4646a58e49b802119adcf19.json", "scripts/tables/cache" )
    remove_faulty_cache()
    main()
    while True:
        loop()
        time.sleep(1)
