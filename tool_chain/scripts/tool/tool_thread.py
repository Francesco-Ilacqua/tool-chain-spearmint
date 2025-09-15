import tool_db
import tool_folder 
import random
import subprocess
import os
import tool_terminal
import time
import json
import tool_constants as c

#running task vector
running_tasks = { 'catapult': [], 'DC_ext': [], 'innovus': [] }
#
time_max = c.time_max
sub_tool_list = { 'catapult': ["main", "catapult"], 'DC_ext': ["main", "catapult", "DC_ext"], 'innovus': ["main", "catapult", "DC_ext", "innovus"] }

no_timeout = c.no_timeout

def flush_running_tasks():
    #this functions flushes all running tasks, marks them as new
	global running_tasks
	tool_terminal.terminal_clean_all()
	running_tasks = { 'catapult': [], 'DC_ext': [], 'innovus': [] }
	for i in range( len( tool_db.json_data)):
		tool_db.json_data[index]["tool_chain"]["status"] = "new"

def my_min():
    #return the current time in minutes, rounded at the 2 digit
	return round(time.time()/60, 2)

def running_task_end():
    #checks if all tasks are in end state
	for item in range(len( tool_db.json_data )):
		if tool_db.json_data[item]["tool_chain"]["status"] != "end":
			return False #say false, because this way doesnt start enything
	return True

def init_thread( json_db_location, no_timeout_=False ):
	global no_timeout
	no_timeout = no_timeout_
    #initialized the script
	global running_tasks
	tool_db.read_json( json_db_location )
	#all_new( )
	#print( tool_db.json_data[0] )
	# add_new()
	#catapult_thread( 0 )
	#print( tool_db.json_data[0] )
	#flush_running_tasks
	#running_tasks = tool_terminal.tmux_ls_to_running_tasks()
	
def generic_thread( tool, index):
	#launches the execution of a generic task, reciving as input the number and the tool used
	timeout = tool_folder.read_timeout( tool_db.json_data[index], tool)
	#print( timeout, time_max[tool] )
	if timeout >= time_max[tool] and ( not no_timeout ):
		#here is checked if the task is already time up
		tool_db.list_dict_status_update( tool_db.json_data[index]["tool_chain"]["index"], sub_tool_list[tool],  tool+"_timeout")
	elif tool == "catapult":
		catapult_thread(index)
	elif tool == "DC_ext":
		DC_ext_thread(index)
	elif tool == "innovus":
		if tool_db.json_data[index]["innovus"]["netlist_inn"] != "None":
			#here is checking if innovus has to be done, if netlist field is empty this step is skipped
			innovus_thread(index)
		else:
			tool_db.list_dict_status_update( tool_db.json_data[index]["tool_chain"]["index"], sub_tool_list[tool],  "skipped")
	else:
		print("error tool")
		
def catapult_thread(index):
    #here is launched the execution of the catapult script
	if index > len(tool_db.json_data):
		return 1
	#if tool_db.json_data[int(index)]["status"] != "catapult_ready":
		#return 2
	tool_db.json_data[index]["tool_chain"]["status"] = "catapult_busy"
	tool_db.list_dict_update_status( tool_db.list_index_finder_by_keys( index, ["main", "catapult"] ), "catapult_busy" )
	dir_path = tool_folder.generic_tool_dir( "catapult", tool_db.json_data[index] )
	if not os.path.exists(dir_path):
		os.makedirs(dir_path)
	tool_db.generate_tcl_script( tool_db.json_data[index], tool_folder.script_path( "catapult", tool_db.json_data[index] ), "scripts/catapult/"+tool_db.json_data[index]["catapult"]["s_cata"])
	running_tasks["catapult"].append( index )
	tool_db.json_data[index]["catapult_report"] = {}
	tool_db.json_data[index]["catapult_report"]["time_start"] = my_min()
	tool_terminal.terminal_cata( tool_db.json_data[index] )
	return 0

def DC_ext_thread(index):
    #here new DC_ext tasks are launched
	if index > len(tool_db.json_data):
		return 1
	#if tool_db.json_data[index]["status"] != "DC_ext_ready":
	 #   return 2
	tool_db.json_data[index]["tool_chain"]["status"] = "DC_ext_busy"
	tool_db.list_dict_update_status( tool_db.list_index_finder_by_keys( index, ["main", "catapult", "DC_ext"] ), "DC_ext_busy" )
	dir_path = tool_folder.generic_tool_dir( "DC_ext", tool_db.json_data[index] )
	if not os.path.exists(dir_path):
		os.makedirs(dir_path)
	tool_db.generate_tcl_script( tool_db.json_data[index], tool_folder.script_path( "DC_ext", tool_db.json_data[index] ), "scripts/design_compiler/"+tool_db.json_data[index]["DC_ext"]["s_dce"])
	running_tasks["DC_ext"].append( index )
	tool_db.json_data[index]["DC_ext_report"] = {}
	tool_db.json_data[index]["DC_ext_report"]["time_start"] = my_min()
	tool_terminal.terminal_dce( tool_db.json_data[index] )
	return 0
	
def innovus_thread(index):
    #here new innovus instances are launched
	global json_data
	if index > len(tool_db.json_data):
		return 1
	#if tool_db.json_data[index]["status"] != "innovus_ready":
	 #   return 2
	tool_db.json_data[index]["tool_chain"]["status"] = "innovus_busy"
	tool_db.list_dict_update_status( tool_db.list_index_finder_by_keys( index, ["main", "catapult", "DC_ext", "innovus"] ), "innovus_busy" )
	dir_path = tool_folder.generic_tool_dir( "innovus", tool_db.json_data[index] )
	if not os.path.exists(dir_path):
		os.makedirs(dir_path)
	status = tool_folder.innovus_preparator( tool_db.json_data[index] )
	if status == False:
		tool_db.json_data[index]["tool_chain"]["status"] = "catapult_ready"
		os.remove(os.path.join(tool_folder.generic_tool_dir( "DC_ext", tool_db.json_data[index]), "DC_ext_report.check"))
		return 1
	tool_db.generate_tcl_script( tool_db.json_data[index], tool_folder.script_path( "innovus", tool_db.json_data[index] ), "scripts/innovus/"+tool_db.json_data[index]["innovus"]["s_inn"]+"/layout.tcl")
	running_tasks["innovus"].append( index )
	tool_db.json_data[index]["innovus_report"] = {}
	tool_db.json_data[index]["innovus_report"]["time_start"] = my_min()
	tool_terminal.terminal_inn( tool_db.json_data[index] )
	return 0

def thread_terminal_kill( index ):
    #here the tmux session is killed ny index
	tool_terminal.terminal_kill_by_index( index )
	if index in running_tasks["catapult"]:
		running_tasks["catapult"].remove(index)
		#tool_db.json_data[index]["catapult_report"]["time_end"] = 0
		#tool_db.json_data[index]["catapult_report"]["time_end"] = my_min()
	elif index in running_tasks["DC_ext"]:
		running_tasks["DC_ext"].remove(index)
		#tool_db.json_data[index]["DC_ext_report"]["time_end"] = 0
		#tool_db.json_data[index]["DC_ext_report"]["time_end"] = my_min()
	elif index in running_tasks["innovus"]:
		running_tasks["innovus"].remove(index)
		#tool_db.json_data[index]["innovus_report"]["time_end"] = 0
		#tool_db.json_data[index]["innovus_report"]["time_end"] = my_min()
	else:
		print("error pop out running_tasks")
		
def index_finder_by_status( status ):
    #is returned the first element of the database with the correspondig status field
	return tool_db.index_finder_by_status( status )

def find_tool_by_index( index ):
    #here based on the index of the voice in the db, is returned the tool
	return tool_db.json_data[index]["tool_chain"]["status"].split('_')[0]

def out_of_time():
    #this function testes the timeouts
	for tool in running_tasks:
		for element in running_tasks[tool]:
			try:
				if tool_db.json_data[element][tool+"_report"]["time_start"] == 0:
					pass  # Nessuna azione se il tempo di avvio è già 0
			except Exception as e:
				tool_db.json_data[element][tool+"_report"]["time_start"] = -1
			
			if my_min() - tool_db.json_data[element][tool+"_report"]["time_start"] > time_max[tool] or  tool_db.json_data[element][tool+"_report"]["time_start"] == 0:
				thread_terminal_kill(element)
				tool_db.json_data[element]["tool_chain"]["status"] = tool+"_timeout"
				tool_db.list_dict_status_update( tool_db.json_data[element]["tool_chain"]["index"], sub_tool_list[tool],  tool+"_timeout")
				tool_folder.timeout_touch( tool_db.json_data[element], tool, time_max[tool])
				return tool+"_"+str(element)+"_timeout"

# def add_new():
#     #here are added new db, source files
# 	for index, element in enumerate(tool_db.json_data):
# 		if tool_db.json_data[index]["tool_chain"]["status"] == "new":
# 			tool_db.json_data[index]["tool_chain"]["status"] = "catapult_ready"

def all_new():
	for index, element in enumerate(tool_db.json_data):
		tool_db.json_data[index]["tool_chain"]["status"] = "new"
  
def all_change_status( status ):
	for index, element in enumerate(tool_db.json_data):
		tool_db.json_data[index]["tool_chain"]["status"] = status
		
def import_new_dbs( new_path, loaded_path ):
    tool_db.import_new_dbs( new_path, loaded_path) 

##############################################################end of script
def test():
    #test function to test the script
	init_thread( './scripts/tables/var_all.json' )
	#catapult_thread(101)
	tool_folder.catapult_export( tool_db.json_data[101], True )

