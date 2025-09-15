import json
import tool_folder
import os
import shutil
import logging
import time
import tool_exchange as tex
import tool_sync_client as tsc
import tool_constants as tc

def hash_db_name(data):
    return tex.generate_db_name_cache(data)

# Configure logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

# Global variable to store JSON data
json_data = []

req_spearmint = []

response_spearmint = []

json_data_hashed = []

spearmint_id_running = []

statistics={}

def statistics_status():
    statistics={}
    spearmint_id_running = []
    for item in json_data:
        ss = item["tool_chain"].get("status")
        if ss not in statistics.keys():
            statistics[ss] = 1 
        else:
            statistics[ss] = statistics[ss] + 1
            
        if ss != "end" and ss != None:
            aa = item["tool_chain"].get("spearmint_id_number")
            if aa != None:
                spearmint_id_running.append(aa)
    return statistics, spearmint_id_running

def update_list_vars():
    req_spearmint=[]
    json_data_hashed=[]
    for item in json_data:
        hh = item["tool_chain"].get("hash_id")
        rq = item["tool_chain"].get("req_name")
        json_data_hashed.append(hh)
        req_spearmint.append(rq)
        
update_list_vars()

def read_json(file_path):
    # Initialize json_data to an empty list
    logging.debug(f"reading json file : {file_path}")
    global json_data
    json_data = []
    try:
        with open(file_path, 'r') as json_file:
            json_data = json.load(json_file)
    except FileNotFoundError:
        logging.error("Error: File not found at {}".format(file_path))
    except json.JSONDecodeError:
        logging.error("Error: Unable to decode JSON data from {}".format(file_path))
    except Exception as e:
        logging.error("An unexpected error occurred: {}".format(e))
    enumeration_db()

def enumeration_db():
    # Enumerates the database voices
    logging.debug(f"enumerating db : {len(json_data)}")
    for index, dictionary in enumerate(json_data):
        dictionary["tool_chain"]['index'] = int(index)

def generate_tcl_script(dictionary, output_file, source_script_to_append):
    index_= dictionary["tool_chain"]["index"]
    logging.debug(f"generating .tcl for {index_}, output_file: {output_file}")
    #print( dictionary, output_file, source_script_to_append )
    if "catapult_report" in dictionary:
        del dictionary["catapult_report"]
    if "DC_ext_report" in dictionary:
        del dictionary["DC_ext_report"]
    if "innovus_report" in dictionary:
        del dictionary["innovus_report"]
    # Generate Tcl script with variables defined in the dictionary
    # in the output_file and append the script contained in source_script_to_append
    with open(output_file, 'w') as tcl_file:
        tcl_file.write("# script generated with tool_chain\n")
        for key, value in dictionary.items():
            for kk, vv in value.items():
                tcl_file.write('set {} "{}"\n'.format(kk, vv))
        tcl_file.write( "set catapult_path "+ tool_folder.generic_tool_dir( "catapult", dictionary )+"\n")
        tcl_file.write( "set DC_ext_path "+ tool_folder.generic_tool_dir( "DC_ext", dictionary )+"\n")
        tcl_file.write( "set innovus_path "+ tool_folder.generic_tool_dir( "innovus", dictionary )+"\n")
  
        # Open the specified Tcl script file and append its content
        with open(source_script_to_append, 'r') as source_tcl_file:
            tcl_file.write('# Appending content from another Tcl script\n')
            tcl_file.write(source_tcl_file.read())

def index_finder_by_status(status):
    for item in json_data:
        #print( item["tool_chain"] )
        if item["tool_chain"]["status"] == status:
            return item["tool_chain"]["index"]

def list_index_finder( dict_name, sub_dict ):
    list_ = []
    for item in json_data:
        if item[dict_name] == sub_dict:
            list_.append(item["tool_chain"]["index"])
    return list_

def list_index_finder_by_keys( index, list_of_keys ):
    dictionary = json_data[int(index)]
    list_ = []
    dict_ = {}
    for key in list_of_keys:
        dict_[key] = dictionary[key]
    for item in json_data:
        if all(key in item for key in dict_):
            if all(item[key] == value for key, value in dict_.items()):
                list_.append(item["tool_chain"]["index"])
    return list_
    
def list_dict_update_status( list_, status ):
    global json_data
    for item_ in list_:
        json_data[item_]["tool_chain"]["status"] = status

def list_dict_status_update( index_, list_of_keys, status_ ):
    list_dict_update_status( list_index_finder_by_keys( index_, list_of_keys ), status_)

def index_x_index( index_ ):
    for real_index, item in enumerate(json_data):
        if item["tool_chain"]["index"] == index_:
            return real_index

def report_similar( item_, tool_, report ):
    global json_data
    if tool_ == "catapult":
        list_ = list_index_finder_by_keys( item_, ["main", "catapult"])
        for el_list_ in list_:
            json_data[el_list_][tool_+"_report"] = report
            json_data[el_list_]["tool_chain"]["status"] = next_status(tool_)
    if tool_ == "DC_ext":
        list_ = list_index_finder_by_keys( item_, ["main", "catapult", "DC_ext"])
        for el_list_ in list_:
            json_data[el_list_][tool_+"_report"] = report
            json_data[el_list_]["tool_chain"]["status"] = next_status(tool_)
    if tool_ == "innovus":
        list_ = list_index_finder_by_keys( item_, ["main", "catapult", "DC_ext", "innovus"])
        for el_list_ in list_:
            json_data[el_list_][tool_+"_report"] = report
            json_data[el_list_]["tool_chain"]["status"] = next_status(tool_)

#rivedere
def catapult_flush_higher_freq_by_index(index):
    provided_dict = json_data[index]
    for current_dict in json_data:
        try:
            if current_dict["tool_chain"]["index"] != provided_dict["tool_chain"]["index"]:
                # Check if all key-value pairs (except "index" and "freq") match
                if (all(current_dict["main"][key] == provided_dict["main"][key] ) for key in current_dict if key not in ["freq"]):
                    if all( current_dict["catapult"][key] == provided_dict["catapult"][key] for key in current_dict ):
                        # Compare the "freq" values
                        if current_dict["main"]["FREQ"] > provided_dict["main"]["FREQ"]:
                            current_dict["tool_chain"]["status"] = "catapult_not_enough_resources"
        except Exception as e:
            print(f"except in tool_db : {e}")

def remove_duplicates(unique_key="tool_chain"):
    global json_data
    seen_entries = set()
    unique_entries = []
    for entry in json_data:
        if unique_key in entry:
            filtered_entry = {key: value for key, value in entry.items() if key != unique_key}
            entry_tuple = tuple(filtered_entry.items())
            if entry_tuple not in seen_entries:
                seen_entries.add(entry_tuple)
                unique_entries.append(entry)
        else:
            unique_entries.append(entry)
    json_data = unique_entries

def list_files_with_extension(directory, extension=".json"):
    # Get the list of files in the directory
    files = os.listdir(directory)
    # Filter files with the desired extension
    files_with_extension = [file for file in files if file.endswith(extension)]
    return files_with_extension

def merge_to_db( update_db ):
    global json_data
    #print(update_db)
    #checking for differences
    for new_item in update_db:
        diff = 0
        #print(new_item)      
        for item in range(len(json_data)):
                for key, value in json_data[item].items() :
                    if key in [ "main", "catapult", "DC_ext", "innovus" ] :        
                        #print(json_data)
                        if json_data[item][key] != new_item[key] :
                                    diff = 1
                        else :
                            if json_data[item] != new_item :
                                diff = 1
        #print(json_data)
        #merging if no diff
        if diff == 1 or json_data == []:
            json_data = json_data + [ new_item ]
    #re_enumerate
    enumeration_db()
    

def import_new_dbs(path, loaded_path):
    list_db = list_files_with_extension(path)
    update_db = []
    
    for element in list_db:
        while True:  # Loop until the file is successfully read
            try:
                with open(path+"/"+element, 'r') as file:
                    loaded_data = json.load(file)
                break  # Exit the loop if the file is read successfully
            except Exception as e:
                logging.error(f"Error while reading file '{element}': {e}")
                logging.info("Retrying in 1 second...")
                time.sleep(1)
        #print(loaded_data)
        if loaded_data["tool_chain"]["status"] in ["request-only"]:
            logging.info("request-only")
        else:
            update_db.append(loaded_data)
    
    merge_to_db(update_db)
    
    if not os.path.exists(loaded_path):
        os.makedirs(loaded_path)
    
    for element in list_db:
        source_path = os.path.join(path, element)
        destination_path = os.path.join(loaded_path, element)
        shutil.move(source_path, destination_path)
  
def import_spearmint():
    global json_data
    global req_spearmint
    global json_data_hashed
    req, req_name = tsc.push_requests(already_loaded=req_spearmint,filter_grater=640)
    loaded=0
    non_loaded=0
    for i in range(len(req)):
        req[i]=recursively_sort_dict(req[i])
        tmp_hash=hash_db_name(req[i])
        spid = req[i]["tool_chain"].get("spearmint_id_number")
        if spid == None:
            bb = False
        elif spid > 640:
            bb= True
        else:
            bb=False
        if (req_name[i] not in req_spearmint) and bb:
            req[i]["tool_chain"]["req_name"]=req_name[i]
            req[i]["tool_chain"]["hash_id"]=hash_db_name(req[i])
            json_data = json_data + [ req[i] ]
            req_spearmint = req_spearmint + [ req_name[i] ]
            json_data_hashed= json_data_hashed + [ tmp_hash ]
            #logging.info(f"recived from server spearmint {req_name[i]} request")
            loaded=loaded+1
        else:
            for item in json_data:
                hh = item["tool_chain"].get("req_name")
                if req_name[i] == hh and item["tool_chain"]["status"]=="end":
                    #pass
                    esport_spearmint_unique(item)
                    item["tool_chain"]["status"]="catapult_ready"
            #logging.info(f"recived from server spearmint {req_name[i]} requests, but already loaded")
            non_loaded=non_loaded+1
    if loaded > 0:
        enumeration_db()
        logging.info(f"loaded STC:{loaded}/{loaded+non_loaded}")
    #else:
    #    print("X", end="")
    
    #req[i]=recursively_sort_dict(req[i])
    
def import_spearmint_2(starting_req=tc.starting_iteration):
    global json_data
    global req_spearmint
    pending_list=[]
    pending_list=tsc.list_pending_requests()
    loaded=0
    for pending_req in pending_list:
        n = int(pending_req.split("x")[1].split(".")[0])
        if n > starting_req and tc.acc_filter in pending_req:
            if (pending_req not in req_spearmint):
                request_data=tsc.get_request(pending_req)
                if request_data is None:
                    continue
                spid = request_data["tool_chain"].get("spearmint_id_number")
                # if is not loaded
                tmp_hash=hash_db_name(request_data)
                request_data["tool_chain"]["req_name"]=pending_req
                request_data["tool_chain"]["hash_id"]=tmp_hash
                # appends the variables
                json_data = json_data + [ request_data ]
                req_spearmint = req_spearmint + [ pending_req ]
                #logging.info(f"recived from server spearmint {req_name[i]} request")
                loaded+=1
            else:
                for item in json_data:
                    hh = item["tool_chain"].get("req_name")
                    if pending_req == hh and item["tool_chain"]["status"]=="end":
                        #pass
                        #esport_spearmint_unique(item)
                        item["tool_chain"]["status"]="catapult_ready"
                        logging.info(f"still_pending request, but already send : {pending_req}, reverted to 'catapult_ready'")
                #logging.info(f"recived from server spearmint {pending_req} requests, but already loaded")
    if loaded > 0:
        enumeration_db()
        logging.info(f"loaded STC:{loaded}/{len(pending_list)}")
    #else:
    #    print("X", end="")
    
def esport_spearmint():
    for item in json_data:
        if item["tool_chain"]["status"]=="end":
            req_name = item["tool_chain"].get("req_name")
            if req_name != None:
                esport_spearmint_unique(item)
    
def esport_spearmint_unique(data):
    req_name = "Req_"+data["tool_chain"].get("spearmint_id")+".json"
    tsc.generate_response(data, req_name )
    

def next_status( tool ):
    if tool == "catapult": return "DC_ext_ready"
    if tool == "DC_ext": return  "innovus_ready"
    if tool == "innovus": return "end"
 
def hash_data_all():
    global json_data
    for index in range(len(json_data)):
        hashing_data(index)

def hashing_data(index):
    global json_data
    no_rule="_report"
    exceptions = [ "tool_chain" ]
    item=json_data[index]
    for key, value in item.items():
    # in key there is the tool
        if (key != exceptions) and (not( no_rule in key)):
            temp = tool_folder.generic_tool_dir( key, item )
            json_data["tool_chain"]["hash"][key]= temp
   
def recursively_sort_dict(dictionary):
    # Check if the object is a dictionary
    if isinstance(dictionary, dict):
        # Recursively sort each item (value) and the keys
        return {k: recursively_sort_dict(v) for k, v in sorted(dictionary.items())}
    # If it is a list, sort each element
    elif isinstance(dictionary, list):
        return [recursively_sort_dict(element) for element in dictionary]
    # If it's a single item (not a dictionary or list), return it as is
    else:
        return dictionary

def test():
    read_json( "./scripts/tables/tt/database.json" )
    #print(json_data)
    import_new_dbs ( "./scripts/tables/tt/new" )
    #print(json_data)
    with open( "xx.json", 'w') as json_file:
        json.dump( json_data, json_file)

#test()
