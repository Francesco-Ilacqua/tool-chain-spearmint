import json
import tool_folder

# Global variable to store JSON data
json_data = []

def read_json(file_path):
    # Initialize json_data to an empty list
    global json_data
    json_data = []

    try:
        with open(file_path, 'r') as json_file:
            json_data = json.load(json_file)
    except FileNotFoundError:
        print("Error: File not found at {}".format(file_path))
    except json.JSONDecodeError:
        print("Error: Unable to decode JSON data from {}".format(file_path))
    except Exception as e:
        print("An unexpected error occurred: {}".format(e))
    enumeration_db()

def enumeration_db():
    # Enumerates the database voices
    for index, dictionary in enumerate(json_data):
        dictionary["tool_chain"]['index'] = int(index)

def sub_vector(list_of_dictionaries, desired_key, desired_value):
    # Returns a sub-vector of dictionaries
    subvector = [dictionary for dictionary in list_of_dictionaries if dictionary.get(desired_key) == desired_value]
    return subvector

def return_dictionary(index):
    # Returns the dictionary starting from a unique progressive index
    global json_data
    for dictionary in json_data:
        if dictionary["tool_chain"]["index"] == index:
            return dictionary

def new_state_index(index, new_status):
    global json_data
    json_data[index]["tool_chain"]["status"] = new_status

def generate_tcl_script(dictionary, output_file, source_script_to_append):
    # Generate Tcl script with variables defined in the dictionary
    # in the output_file and append the script contained in source_script_to_append
    with open(output_file, 'w') as tcl_file:
        tcl_file.write("# script generated with work_gen.py\n")
        for key, value in dictionary.items():
            for kk, vv in value.items():
                tcl_file.write('set {} "{}"\n'.format(kk, vv))
        tcl_file.write( "set catapult_path "+ tool_folder.generic_tool_dir( "catapult", dictionary ))
        # Open the specified Tcl script file and append its content
        with open(source_script_to_append, 'r') as source_tcl_file:
            tcl_file.write('\n# Appending content from another Tcl script\n')
            tcl_file.write(source_tcl_file.read())

def index_finder_by_status(status):
    for item in json_data:
        if item["tool_chain"]["status"] == status:
            return item["tool_chain"]["index"]

#rivedere
def catapult_flush_higher_freq_by_index(index):
    provided_dict = json_data[index]
    for current_dict in json_data:
        if current_dict["tool_chain"]["index"] != provided_dict["tool_chain"]["index"]:
            # Check if all key-value pairs (except "index" and "freq") match
            if (all(current_dict["main"][key] == provided_dict["main"][key] ) for key in current_dict if key not in ["freq"]):
                if all( current_dict["catapult"][key] == provided_dict["catapult"][key] for key in current_dict ):
                	# Compare the "freq" values
                    if current_dict["main"]["FREQ"] > provided_dict["main"]["FREQ"]:
                        current_dict["tool_chain"]["status"] = "catapult_not_enough_resources"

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

