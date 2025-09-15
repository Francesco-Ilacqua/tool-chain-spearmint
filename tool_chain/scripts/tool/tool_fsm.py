import tool_thread as th 
import tool_checks 
import sys
import shutil

#mport tool_panda

import os
import json
import random
import threading
import time     
import re 
import tool_constants as c
import tool_exchange as tex

running_license = c.running_license
tool_list = c.tool_list
force_redo = c.force_redo
server_mode = c.server_mode
all_catapult_ready = c.all_catapult_ready
no_timeout = c.no_timeout

sys_args = sys.argv[1:]
if "force_redo" in sys_args:
    force_redo = True
if "server_mode" in sys_args:
    server_mode = True
if  "all_catapult_ready" in sys_args:
    all_catapult_ready = True
if  "no_timeout" in sys_args:
    no_timeout = True
    
def copy_file(orig_path, dest_path):
    try:
        shutil.copy(orig_path, dest_path)  # Copy the file from orig_path to dest_path
        #print(f"File copied from {orig_path} to {dest_path}")  # Print a success message
    except FileNotFoundError as e:
        print(f"Error: the file {orig_path} does not exist.")  # Handle FileNotFoundError
    except PermissionError as e:
        print(f"Error: permission denied to access {orig_path} or {dest_path}.")  # Handle PermissionError
    except Exception as e:
        print(f"An error occurred: {e}")  # Handle any other exception

    

def init_env():
    global running_license
    #initializes the other scripts and envirorment
    th.init_thread( c.input_database_location, no_timeout )
    if all_catapult_ready:
        th.all_change_status( "catapult_ready" )
    if True:
        th.all_change_status( "end" )

    
def save_database( file_name = c.input_database_location):
    #performs the save operation of the database
    #copy_file( file_name, c.backup_database_location )
    with open( file_name, 'w') as json_file:
        json.dump(th.tool_db.json_data, json_file)

    
def status_changer_by_index( index, status):
    #dummy function to make easier the change of status
    th.tool_db.json_data[index]["status"] = status

def next_status( tool ):
    #basically recives as input the tool name and generates the next tool in the tool chain
    if tool == "catapult": return "DC_ext_ready"
    if tool == "DC_ext": return  "innovus_ready"
    if tool == "innovus": return "end"
    

def infinite_loop():
    #infinite loop that checks for the correct execution
    #time.sleep(1)
    for tool in tool_list:
        #for each tool_these checks are performed
        for item in th.running_tasks[tool]:
            # Checking for each running task
            if tool == "catapult" and tool_checks.search_line(tool, th.tool_db.json_data[item], "solution/catapult.log", "could not schedule even with unlimited resources") == 0:
                # Not enough resources for catapult only, so catapult cannot schedule this accellerator
                th.tool_db.catapult_flush_higher_freq_by_index(item)
                th.tool_db.json_data[item]["tool_chain"]["status"] = "catapult_not_enought_resources"
                th.thread_terminal_kill(item)
            if tool == "catapult" and tool_checks.search_line(tool, th.tool_db.json_data[item], "solution/catapult.log", "# Error: go: error transforming design") == 0:
                # error during tool run
                #th.tool_db.catapult_flush_higher_freq_by_index(item)
                th.tool_db.json_data[item]["tool_chain"]["status"] = "catapult_error"
                th.thread_terminal_kill(item)
            if tool_checks.search_line(tool, th.tool_db.json_data[item], "solution/catapult.log", "not enough licenses"):
                # Not enough licenses, this is disabled because catapult has infinite licenses
                # running_license[tool] = running_license[tool] - 1                #the number of licenses will be decreased
                # th.tool_db.json_data[item]["status"] = tool + "_ready"        #the line on database will be marked as ready, so could be retried
                # th.thread_terminal_kill(item)                                    #the tmux session which runs this item will be closed
                pass
            if tool_checks.check_by_code(tool, th.tool_db.json_data[item], tool + "_report.check"):
                #this checks if the execution of the tcl script has generated the ".check" file in the working directory, which is placed at the end
                th.tool_db.json_data[item]["tool_chain"]["status"] = tool + "_reporting"
                report = tool_checks.generic_tool_report( tool, th.tool_db.json_data[item], True )
                th.tool_db.json_data[item][tool+"_report"] = report
                th.thread_terminal_kill(item)
                th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)
                th.tool_db.report_similar( item, tool, report )
            if tool_checks.check_by_code(tool, th.tool_db.json_data[item], "tmux.end"):
                if not tool_checks.check_by_code(tool, th.tool_db.json_data[item], tool + "_report.check"):
                    th.tool_db.json_data[item]["tool_chain"]["status"] = tool+"_error"
                    th.thread_terminal_kill(item)
            if os.path.exists("error_db_status"):
                print("error_db_status_or_report")
                report_all()
                os.remove("error_db_status")
            #checks for timeout
            if not no_timeout:
                print (th.out_of_time() )
            # generates backup if ended
            if (th.tool_db.json_data[item]["tool_chain"]["status"] == "end" ) or ( "error" in th.tool_db.json_data[item]["tool_chain"]["status"]) :
                tex.generate_cache_file(input_file="", dict_data=th.tool_db.json_data[item])
   
def new_job():
    #this function manages the start of new tasks
    #for item in th.tool_db.json_data:
    #    if (item["tool_chain"]["status"] == "end" ) or ( "error" in item["tool_chain"]["status"]) :
    #        tex.generate_cache_file(input_file="", dict_data=item)
    #        #th.tool_db.json_data.remove(item)  # removes completed iteration from db
    
    for tool in tool_list:
    #for each tool is checked
        if len(th.running_tasks[tool]) < running_license[tool]:
        #if the lengh of the running task vector is less than the number of licenses, a new task can be started
            new_index = th.index_finder_by_status( str(tool +"_ready"))
            
            # a new index to a new task to launch is generated based on the search of a status field containing tool+"_ready"
            if (new_index is not None):
                if (tool_checks.check_by_code( tool, th.tool_db.json_data[new_index], tool+"_report.check")):
                    #checks if the ".check" file is present so the execution, couldbe skipped if not forced 
                    report = tool_checks.generic_tool_report( tool, th.tool_db.json_data[new_index], False )
                    th.tool_db.json_data[new_index][tool+"_report"] = report
                    th.tool_db.json_data[new_index]["tool_chain"]["status"] = next_status ( tool )
                    if force_redo:
                        th.generic_thread( tool, new_index)
                else :
                    th.generic_thread( tool, new_index)
                    
def new_specific_job( tool, index ):
    #here it is possible to force the execution of a known tool
    th.generic_thread( tool, index)                        

def report_all():
    #this function performs the report extraction + save on the database
    for item, dictionary in enumerate(th.tool_db.json_data):
        for tool in tool_list:
            report = tool_checks.generic_tool_report( tool, th.tool_db.json_data[item] )
            th.tool_db.json_data[item][tool+"_report"] = report

def status_update():
    #this instruction performs the update of the database, by adding all report files generated
    for tool in tool_list:
        for item in range( len(th.tool_db.json_data)):
            if tool_checks.check_by_code(tool, th.tool_db.json_data[item], tool + "_report.check"):
                report = tool_checks.generic_tool_report( tool, th.tool_db.json_data[item], False )
                th.tool_db.json_data[item][tool+"_report"] = report
                th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)
                if next_status(tool) == "end":
                    #print("removing ended maybe")
                    #remove_ended_processes()
                    tex.generate_cache_file( None, dict_data=th.tool_db.json_data[item])
    
def remove_ended_processes():
    for item in reversed(range(len(th.tool_db.json_data))):
        print(item)
        if ( th.tool_db.json_data[item]["tool_chain"]["status"] == "end" ) :
            # add some cleaning command
            tex.generate_cache_file( None, dict_data=th.tool_db.json_data[item])
            th.tool_db.json_data.pop(item)
            
        elif ( "error" in th.tool_db.json_data[item]["tool_chain"]["status"] ):
            tex.generate_cache_file( None, output_dir=c.failed_database_location, dict_data=th.tool_db.json_data[item])
            th.tool_db.json_data.pop(item)


def main():
    #                                            # at this step of execution there isn' t any report information, because the db, could be new
    init_env()                                    #initialize the envirorment
    status_update()                                #updates the status of execution of each script
    report_all()                                #performs the report 
    save_database()                                #performs the save of the database


    while not ( th.running_task_end() and False ):
        #infinite loop where could be run new tasks until, all task are end
        if server_mode:
            th.import_new_dbs( c.new_database_location, c.loadaded_database_location )#loads new db, for job update
        infinite_loop()                            #here all checks are performed
        save_database()                            #the database is saved
        print( th.running_tasks, "\n" )            #are printed the currrently running tasks
        time.sleep(10)                            #the execution is in sleep for 1 sec for refresh, and not fast loops
        new_job()                                #new jobs are run
        print( "th run_task end :", th.running_task_end())
    

if __name__ == "__main__":
    main()
