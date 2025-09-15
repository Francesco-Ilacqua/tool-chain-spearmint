import json
import tool_folder
import os
import shutil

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
						print(json_data)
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
		while True:  # Loop fino a quando il file viene letto con successo
			try:
				with open(path+"/"+element, 'r') as file:
					loaded_data = json.load(file)
				break  # Esci dal loop se il file viene letto con successo
			except Exception as e:
				print(f"Errore durante la lettura del file '{element}': {e}")
				print("Riprovo tra 1 secondo...")
				time.sleep(1)
		#print(loaded_data)
		if loaded_data["tool_chain"]["status"] in ["request-only"]:
			print("request-only")
		else:
			update_db.append(loaded_data)
	
	merge_to_db(update_db)
	
	if not os.path.exists(loaded_path):
		os.makedirs(loaded_path)
	
	for element in list_db:
		source_path = os.path.join(path, element)
		destination_path = os.path.join(loaded_path, element)
		shutil.move(source_path, destination_path)

def next_status( tool ):
	if tool == "catapult": return "DC_ext_ready"
	if tool == "DC_ext": return  "innovus_ready"
	if tool == "innovus": return "end"

def add_time_start( index, tool, time_):
	json_data[index][tool+"_report"]["start_time"] = time_

def add_time_run( index, tool, time_):
	json_data[index][tool+"_report"]["start_time"] = time_

def get_time_start( index, tool):
   return json_data[index][tool+"_report"]["start_time"]


def test():
	read_json( "./scripts/tables/tt/database.json" )
	#print(json_data)
	import_new_dbs ( "./scripts/tables/tt/new" )
	#print(json_data)
	with open( "xx.json", 'w') as json_file:
		json.dump( json_data, json_file)

#test()
