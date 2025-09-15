import os
import glob
import shutil
import json
import hashlib
import argparse
import logging


def source_eda_tools():
	#returns the cmd to initiate all eda tools variables
	#return "source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools.sh"
	return "source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools_new.sh"

def dictionary_to_string( dictionary ):
	# Create a list of strings in the "key_value" format
	key_value_strings = ['{}_{}'.format(key, value) for key, value in dictionary.items()]
	# Join the strings using the desired separator character (e.g., '__')
	formatted_string = '__'.join(key_value_strings)
	
	return hash_md5(formatted_string)

def hash_md5(input_string):
    # Create an MD5 hash object
    hash_object = hashlib.md5()
    # Update the hash with the input string
    hash_object.update(input_string.encode())
    # Get the MD5 hash as a hexadecimal string
    md5_hash = hash_object.hexdigest()
    return md5_hash


def generic_tool_dir( tool, candidate, to_files = False ):
    #generates the string of the path of each script
	path = tool +"/"+ dictionary_to_string( candidate["main"] )
	if tool == "catapult":
		path = path+"/"+ dictionary_to_string( candidate["catapult"] )
		if to_files:
			path = path + "/solution/sol_name" 
			path = path + "/{}.v1".format ( candidate["main"]["CXX_NAME"] )
			#print(path)
	if tool == "DC_ext":
		path = path+"/"+ dictionary_to_string( candidate["catapult"] )+"/"+ dictionary_to_string( candidate["DC_ext"] )
		if to_files:
			path = path + "/results/results_"
	if tool == "innovus":
		path = path+"/"+ dictionary_to_string( candidate["catapult"] )+"/"+ dictionary_to_string( candidate["DC_ext"] )+"/"+ dictionary_to_string( candidate["innovus"] )
	return path


def script_name( tool, candidates ):
    #generates the script name
	return dictionary_to_string( candidates[tool] )+".tcl"

def script_path( tool, candidates ):
    #generates the path to copy the scipt file
	return generic_tool_dir( tool, candidates )+"/"+script_name( tool, candidates )

#def path_by_check( tool_name, dictionary, code ):		
#	with open( generic_tool_dir( tool_name, dictionary)+"/"+code, 'r') as file:
#		return file.read() 

#def new_db():
#	#return the position of a new json db to merge
#	pass	

def catapult_export( candidates, delete_after ):
	input_path = generic_tool_dir( "catapult", candidates )+"solution"
	project_name, working_folder = catapult_dir(candidates)
	output_path = "output/"+project_name+"/"+working_folder+"/catapult/"

	if not os.path.exists(output_path):
		os.makedirs(output_path)

	source_pattern = input_path+"/sol_name/*.v1/*.vhdl"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/sol_name/*.v1/*.v"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/sol_name/*.v1/*.sdc"
	copy_files( "", source_pattern, output_path)
	
	source_pattern = input_path+"/sol_name/*.v1/*.rpt"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/sol_name/*.v1/*.sdf"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/catapult.log"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/report.txt"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/switching_vhdl/base.saif"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/sol_name/*.v1/gate_synthesis_dc/*_reports"
	copy_folders(source_pattern, output_path)

	file_path = output_path + str(candidates["index"])+".json"
	with open(file_path, 'w') as json_file:
		json.dump(candidates, json_file)
	
	if delete_after:
		pass
		#folder_destroyer( input_path )
	
def copy_files( prefix_name, source_pattern, destination_directory):
	file_list = glob.glob(source_pattern)
	for source_file in file_list:
		# Extract only the file name from the path string
		file_name = os.path.basename(source_file)
		# Prepend to the file name
		file_name = prefix_name + file_name
		# Build the full path for the destination
		destination_path = os.path.join(destination_directory, file_name)
		# Perform the file copy
		shutil.copy2(source_file, destination_path)
		#print(f"File '{file_name}' copied to '{destination_directory}'.")	

def copy_folders(source_pattern, destination_directory):
	folder_list = glob.glob(source_pattern)
	for source_folder in folder_list:
		# Extract only the folder name from the path string
		folder_name = os.path.basename(source_folder)
		# Prepend "catapult_" to the folder name
		folder_name = "" + folder_name
		# Build the full path for the destination folder
		destination_folder = os.path.join(destination_directory, folder_name)
		# Perform the folder copy
		shutil.copytree(source_folder, destination_folder)
		#print(f"Folder '{folder_name}' copied to '{destination_directory}'.")

def folder_destroyer( folder_to_delete ):
    #delete folder with check
	if os.path.exists(folder_to_delete):
		shutil.rmtree(folder_to_delete)
		#print(f"Folder '{folder_to_delete}' deleted successfully.")
	else:
		#print(f"Folder '{folder_to_delete}' does not exist.")
		pass

def catapult_cleaner( dictionary ):
    #performs the clean of catapult files
	path = generic_tool_dir( "catapult", dictionary, to_files = True )
	directories_to_delete = ['/calypto_opt_vhdl', 'capypto_post_pwropt_vhdl', 'CDesignChecker', 'powerpro_vhdl', 'postswitching_vhdl'] 
	files_to_delete = ['/switching_vhdl/base.saif.vcd'] 

	if not os.path.exists(path + "/cleaning.done"):
		for directory in directories_to_delete:
			delete_directory(path+directory)
		for file in files_to_delete:
			delete_file(path+file)
		touch_file(path+"/cleaning.done")


def delete_directory(directory):
    #deletes a directory with exception management
	try:
		shutil.rmtree(directory)
		#print(f"Directory '{directory}' successfully deleted.")
	except OSError as e:
		print(f"Error deleting directory '{directory}': {e}")

def delete_file(file):
    #deletes the file with exception management
	try:
		os.remove(file)
		#print(f"File '{file}' successfully deleted.")
	except OSError as e:
		print(f"Error deleting file '{file}': {e}")

def touch_file(filename):
    #create files like bash: touch
	try:
		with open(filename, 'a'):  # 'a' apre il file in modalità append, crea il file se non esiste
			pass  # Non fa nulla, ma crea il file vuoto
		#print(f"File '{filename}' created successfully.")
	except Exception as e:
		print(f"Error creating file '{filename}': {e}")
		
def timeout_touch( dictionary_, tool_, time_ ):

	file_path = generic_tool_dir( tool_, dictionary_, to_files = False ) + "/timeout"
	with open(file_path, 'w') as file:
		file.write(f'{time_}')
	
def read_timeout(dictionary, tool):
    #reads the timeout file, that contains the time in minutes, that the task was unable to finish
	file_path = generic_tool_dir( tool, dictionary, to_files = False )
	try:
		with open(file_path+"/timeout", 'r') as file:
			content = file.read()
			try:
				number = float(content)
				if number.is_integer(): 
					return int(number)
				else:
					return number
			except ValueError:
				return -2
	except FileNotFoundError:
		return -1

def check_killer(tool_name, element):
	check_path = os.path.join(generic_tool_dir( tool_name, element), f"{tool_name}_report.check")
	try:
		os.remove(check_path)
	except Exception as e:
		logging.error(f"CHECK-KILLER : for element: {element}, file not exists: {check_path}")

def sdc_pathcer( sdc_path, clock ):
    #pathes the sdc file, to clocl scale, sdc_path contains the sdc file location, clock contains the new clock period
	shutil.copy( sdc_path, sdc_path+"_old" )
	file_path = sdc_path 
	temp_file = sdc_path+"_temp" 

	lines_clk = "create_clock [get_ports clk]  -period {}  -waveform {{0 0{}}}\n".format(clock, clock/2)+ "set_propagated_clock [ get_clocks ]\n" 
	with open(file_path, 'r') as file:
		lines = file.readlines()
	with open(temp_file, 'w') as file:
		for line in lines:
			if line.startswith('create_clock [get_ports clk]'):
				file.write(lines_clk)
			elif line.startswith('create_clock -name virtual_io_clk'):
				file.write( "create_clock -name virtual_io_clk  -period {}  -waveform {{ 0 {} }}".format( clock, clock/2) )
			else:
				file.write(line)
	os.replace(temp_file, file_path)

def innovus_preparator(dictionary):
	error = False
	# Copy netlist + sdc
	source_folder = generic_tool_dir(dictionary["innovus"]["inn_src"], dictionary, to_files=True)
	destination_folder = generic_tool_dir("innovus", dictionary) + "/input"
	os.makedirs(destination_folder, exist_ok=True)

	netlist_v_src = source_folder + "/" + dictionary["innovus"]["netlist_inn"] + ".v"
	netlist_sdc_src = source_folder + "/" + dictionary["innovus"]["netlist_inn"] + ".sdc"

	if os.path.isfile(netlist_v_src):
		shutil.copy(netlist_v_src, destination_folder + "/netlist.v")
	else:
		print(f"Netlist file {netlist_v_src} does not exist.")
		error=True

	if os.path.isfile(netlist_sdc_src):
		shutil.copy(netlist_sdc_src, destination_folder + "/netlist.sdc")
	else:
		print(f"SDC file {netlist_sdc_src} does not exist.")
		error=True
		# remove .check and rollback to catapult ready

	file_list = glob.glob(os.path.join("./scripts/innovus/" + dictionary["innovus"]["s_inn"], '*'))

	for file_path in file_list:
		if os.path.isfile(file_path):
			shutil.copy(file_path, generic_tool_dir("innovus", dictionary))
		else:
			print(f"File {file_path} does not exist.")
	if error==True:
		return False
	sdc_pathcer(destination_folder + "/netlist.sdc", 1000 / (dictionary["main"]["FREQ"] * dictionary["innovus"]["F_scale"]))
	return True

# Function that simulates generating output from a file path
def generate_output(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file or path {file_path} does not exist.")
    
    # Simulate file processing
    print(f"Processing the file: {file_path}")
    
    # Simulate output generation
    output = f"Output generated from file {file_path}"
    return output

# This part only runs when the script is executed as a standalone program
if __name__ == "__main__":
    # Define the command-line arguments
    parser = argparse.ArgumentParser(description="Process a file and generate output.")
    
    # Argument for the file path
    parser.add_argument("path", type=str, help="The path to the file to be processed")
    
    # Parse the arguments
    args = parser.parse_args()

    try:
        # Pass the file path to the generate_output function
        with open(args.path, 'r') as file:
            data = json.load(file)
        for tool in [ "catapult", "DC_ext", "innovus" ]:
        	result = generic_tool_dir(tool, data)
        	print(f"PATH : {tool} : {result}")
    except FileNotFoundError as e:
        print(e)
        exit(1)
    except Exception as e:
        print(f"Error during processing: {e}")
        exit(1)