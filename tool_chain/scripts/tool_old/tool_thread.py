import tool_db
import tool_folder 
import random
import subprocess
import os
import tool_terminal
import time


running_tasks = { 'catapult': [], 'DC_ext': [], 'innovus': [] }
time_start  = []
time_max = { 'catapult': 120, 'DC_ext': 60, 'innovus': 240}

def init_thread( json_db_location ):
    #initiate db of done experiments
    tool_db.read_json( json_db_location )
    tool_terminal.terminal_clean_all()
    #print(tool_db.json_data)
    
def generic_thread( name, index):
    #running_time_start = running_time_start + { 'index' : index, 'time' : time.time() }
    if name == "catapult":
        catapult_thread(index)
    elif name == "DC_ext":
        pass
        DC_ext_thread(index)
    elif name == "innovus":
        pass
        #innovus_thread(index)
    else:
        print("error tool")
        
def catapult_thread(index):
    global json_data
    if index > len(tool_db.json_data):
        return 1
    #if tool_db.json_data[int(index)]["status"] != "catapult_ready":
        #return 2e
    #print("catapult_thread n: ", index, "\n", tool_db.json_data[index])
    tool_db.json_data[index]["tool_chain"]["status"] = "catapult_busy"
    dir_path = tool_folder.generic_tool_dir( "catapult", tool_db.json_data[index] )
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    tool_db.generate_tcl_script( tool_db.json_data[index], tool_folder.script_path( "catapult", tool_db.json_data[index] ), "scripts/catapult/"+tool_db.json_data[index]["catapult"]["s_cata"])
    running_tasks["catapult"].append( index )
    print(running_tasks)
    tool_terminal.terminal_cata( tool_db.json_data[index] )
    return 0

def DC_ext_thread(index):
    global json_data
    if index > len(tool_db.json_data):
        return 1
    #if tool_db.json_data[index]["status"] != "DC_ext_ready":
     #   return 2
    #print("DC_ext_thread n: ", index, "\n", tool_db.json_data[index])
    tool_db.json_data[index]["tool_chain"]["status"] = "DC_ext_busy"
    dir_path = tool_folder.generic_tool_dir( "DC_ext", tool_db.json_data[index] )
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    #tool_db.json_data[index]["DC_ext"]["path_"] = tool_folder.path_by_check( "catapult", tool_db.json_data[index], "catapult_report.check") 
    #print( tool_db.json_data[index]["DC_ext"])
    tool_db.generate_tcl_script( tool_db.json_data[index], tool_folder.script_path( "DC_ext", tool_db.json_data[index] ), "scripts/design_compiler/"+tool_db.json_data[index]["DC_ext"]["s_dce"])
    running_tasks["DC_ext"].append( index )
    #print(running_tasks)
    tool_terminal.terminal_dce( tool_db.json_data[index] )
    return 0
	
def innovus_thread(index):
    global json_data
    if index > len(tool_db.json_data):
        return 1
    #if tool_db.json_data[index]["status"] != "innovus_ready":
     #   return 2
    #print("innovus_thread n: ", index, "\n", tool_db.json_data[index])
    tool_db.json_data[index]["status"] != "innovus_busy"
    project_name, working_folder = tool_folder.innovus_dir( tool_db.json_data[index] )
    dir_path = "3_innovus/" + project_name + "/" + working_folder
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    tool_db.generate_tcl_script( tool_db.json_data[index], "3_innovus/" + project_name + "/" + working_folder + "/"+working_folder+".tcl", "scripts/innovus/"+tool_db.json_data[index]["s_inn"])
    running_tasks["innovus"].append( index )
    #print(running_tasks)
    tool_terminal.terminal_inn( index, project_name, working_folder )
    return 0

def thread_terminal_kill( index ):
    tool_terminal.terminal_kill_by_index( index )
    if index in running_tasks["catapult"]:
        running_tasks["catapult"].remove(index)
    elif index in running_tasks["DC_ext"]:
        running_tasks["DC_ext"].remove(index)
    elif index in running_tasks["innovus"]:
        running_tasks["innovus"].remove(index)
    else:
        print("errore pop out running_tasks")
        
def index_finder_by_status( status ):
    return tool_db.index_finder_by_status( status )

def find_tool_by_index( index ):
    return tool_db.json_data[index]["tool_chain"]["status"].split('_')[0]

def out_of_time():
    for tool in running_tasks:
        for element in tool:
			pass
            #if time_start["index"] - time.time() > time_max():
            #    thread_terminal_kill( element )
            #    tool_db.json_data[element]["status"] = tool+"_timeout"
            #    return element

def add_new():
	for index, element in enumerate(tool_db.json_data):
		if tool_db.json_data[index]["tool_chain"]["status"] == "new":
			tool_db.json_data[index]["tool_chain"]["status"] = "catapult_ready"
		
def report_path( tool, dictionary):
	return tool_folder.generic_tool_report( tool, dictionary)

def test():
	init_thread( './scripts/tables/var_all.json' )
	#catapult_thread(101)
	tool_folder.catapult_export( tool_db.json_data[101], True )

