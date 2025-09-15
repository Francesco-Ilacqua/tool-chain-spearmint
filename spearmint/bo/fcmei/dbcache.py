import os
import json

data_path = "./data/buffer.json"

data_main = []



def read_json_file(file_path):
    db_zero()
    try:
        with open(file_path, 'r') as file:
            content = json.load(file)
        return content
    except IOError:
        print("The file %s does not exist." % file_path)
        return None
    except ValueError:
        print("The file %s is not a valid JSON file." % file_path)
        return None
    
def save_json_data(data, file_path):
    try:
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
        print("JSON data saved successfully to.")
    except Exception as e:
        print("Error saving JSON data to : ")
        
def cache_check( check_me ):
    
    global data_main
    if data_main == []:
        return None
    data_main = read_json_file(data_path)
    for item in data_main:
        flag = True
        item["tool_chain"]["job_id"] = 0
        for key, value in check_me.items():
            if item[key] != value:
                flag = False
            if flag == True:
                return item
    return None


def cache_update( new_item ):
    
    global data_main
    data_main = read_json_file(data_path)
    if not ( new_item in data_main ):
        data_main = data_main + [ new_item ]
    save_json_data( data_main, data_path )
        
def clear_cache():
    
    global data_main
    data_main = []
    save_json_data( data_main, data_path )
 
def db_zero():
    if not ( os.path.exists(data_path)):
        clear_cache()
        
        