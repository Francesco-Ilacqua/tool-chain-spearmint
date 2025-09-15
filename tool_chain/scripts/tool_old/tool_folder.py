import os
import glob
import shutil
import json


def source_eda_tools():
    #returns the cmd to initiate all eda tools variables
    return "source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools.sh"

def dictionary_to_string( dictionary ):
	# Create a list of strings in the "key_value" format
	key_value_strings = ['{}_{}'.format(key, value) for key, value in dictionary.items()]
	# Join the strings using the desired separator character (e.g., '__')
	formatted_string = '__'.join(key_value_strings)
	return formatted_string

def generic_tool_dir( tool, candidate, to_files = False ):
	path = tool +"/"+ dictionary_to_string( candidate["main"] )
	if tool == "catapult":
		path = path+"/"+ dictionary_to_string( candidate["catapult"] )
		if to_files:
			path = path + "/catapult_syn_final/Catapult_{}_{}_inch{}_outch{}".format( candidate["main"]["CXX_NAME"], candidate["main"]["MUL_LIST"], candidate["main"]["INCH"], candidate["main"]["OUTCH"] )
			path = path + "/{}.v1".format ( candidate["main"]["CXX_NAME"] )
	if tool == "DC_ext":
		path = path+"/"+ dictionary_to_string( candidate["catapult"] )+"/"+ dictionary_to_string( candidate["DC_ext"] )
	if tool == "innovus":
		path = path+"/"+ dictionary_to_string( candidate["catapult"] )+"/"+ dictionary_to_string( candidate["DC_ext"] )+"/"+ dictionary_to_string( candidate["innovus"] )
	return path

def generic_tool_report( tool, candidates ):
	path = tool +"/"+ dictionary_to_string( candidates["main"] )
	if tool == "catapult":
		path = path+"/"+ dictionary_to_string( candidates["catapult"] )
		path = path+"/"+folder_path( "catapult_syn_final/Catapult*/*.v1" )
	if tool == "DC_ext":
		path = path+"/"+ dictionary_to_string( candidates["catapult"] )+"/"+ dictionary_to_string( candidates["DC_ext"] )
	if tool == "innovus":
		path = path+"/"+ dictionary_to_string( candidates["catapult"] )+"/"+ dictionary_to_string( candidates["DC_ext"] )+"/"+ dictionary_to_string( candidates["innovus"] )
	return path

def script_name( tool, candidates ):
	return dictionary_to_string( candidates[tool] )+".tcl"

def script_path( tool, candidates ):
	return generic_tool_dir( tool, candidates )+"/"+script_name( tool, candidates )

def path_by_check( tool_name, dictionary, code ):        
    with open( generic_tool_dir( tool_name, dictionary)+"/"+code, 'r') as file:
        return file.read() 

def database_archive_dir():
    #return the position of the json of the working json archive
    pass

def new_db():
    #return the position of a new json db to merge
    pass	

def catapult_export( candidates, delete_after ):
	input_path = generic_tool_dir( "catapult", candidates )+"catapult_syn_final"
	project_name, working_folder = catapult_dir(candidates)
	output_path = "output/"+project_name+"/"+working_folder+"/catapult/"

	if not os.path.exists(output_path):
		os.makedirs(output_path)

	source_pattern = input_path+"/Catapult*/*.v1/*.vhdl"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/Catapult*/*.v1/*.v"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/Catapult*/*.v1/*.sdc"
	copy_files( "", source_pattern, output_path)
	
	source_pattern = input_path+"/Catapult*/*.v1/*.rpt"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/Catapult*/*.v1/*.sdf"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/catapult.log"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/report.txt"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/switching_vhdl/base.saif"
	copy_files( "", source_pattern, output_path)

	source_pattern = input_path+"/Catapult*/*.v1/gate_synthesis_dc/*_reports"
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
	if os.path.exists(folder_to_delete):
		shutil.rmtree(folder_to_delete)
    	#print(f"Folder '{folder_to_delete}' deleted successfully.")
	else:
    	#print(f"Folder '{folder_to_delete}' does not exist.")
		pass

