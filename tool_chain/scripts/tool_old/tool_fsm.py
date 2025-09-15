import tool_thread as th 
import tool_checks 
import tool_panda

import json
import random
import threading
import time      

running_license = { 'catapult': 7, 'DC_ext': 4, 'innovus': 4 }
tool_list = "catapult", "DC_ext", "innovus"
time_max = []
force_redo =  False

def init_env():
    th.init_thread( './scripts/tables/database.json' )
    running_license = { 'catapult': 7, 'DC_ext': 4, 'innovus': 4 }
    tool_list = "catapult", "DC_ext", "innovus"
    th.add_new()
    
def save_json():
    with open("./scripts/tables/var_all.json2", 'w') as json_file:
        json.dump(th.tool_db.json_data, json_file)
    
def status_changer_by_index( index, status):
    th.tool_db.json_data[index]["status"] = status

def next_status( tool ):
    if tool == "catapult": return "DC_ext_ready"
    if tool == "DC_ext": return "innovus_ready"
    if tool == "innovus": return "end"
    

def infinite_loop():
    new_job()
    #time.sleep(1)
    for tool in tool_list:
        # Checking for each tool
        for item in th.running_tasks[tool]:
            # Checking for each running task
            if tool == "catapult" and tool_checks.search_line(tool, th.tool_db.json_data[item], "catapult_syn_final/catapult.log", "could not schedule even with unlimited resources") == 0:
                # Not enough resources for catapult only
                th.tool_db.catapult_flush_higher_freq_by_index[item]
                th.tool_db.json_data[item]["status"] = "could not schedule even with unlimited resources"
                th.thread_terminal_kill(item)
            if tool_checks.search_line(tool, th.tool_db.json_data[item], "catapult_syn_final/catapult.log", "not enough licenses"):
                # Not enough licenses
                pass
                # running_license[tool] = running_license[tool] - 1
                # th.tool_db.json_data[item]["status"] = tool + "_ready"
                # th.thread_terminal_kill(item)
            if tool_checks.check_by_code(tool, th.tool_db.json_data[item], tool + "_report.check"):
                th.tool_db.json_data[item]["tool_chain"]["status"] = tool + "_reporting"
                tool_checks.generic_tool_report(tool, th.report_path(tool, th.tool_db.json_data[item]))
                th.thread_terminal_kill(item)
                th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)


   
def new_job():
    #th.out_of_time()
    for tool in tool_list:
        if len(th.running_tasks[tool])< running_license[tool]:
            new_index = th.index_finder_by_status( str(tool +"_ready"))
            if (new_index is not None):
                if (tool_checks.check_by_code( tool, th.tool_db.json_data[new_index], tool+"_report.check")):
                    th.tool_db.json_data[new_index]["tool_chain"]["status"] = next_status ( tool )
                    if force_redo:
                        th.generic_thread( tool, new_index)
                else :
                    th.generic_thread( tool, new_index)

init_env()
for item in range( len( th.tool_db.json_data )):
	for tool in tool_list:
		report = tool_checks.generic_tool_report( tool, th.tool_db.json_data[item] )
		th.tool_db.json_data[item][tool+"_report"] = report
	print( th.tool_db.json_data[item] )

while not True:
    infinite_loop()

save_json()
tool_panda.create_excel("./scripts/tables/var_all.json2", "./scripts/tables/hello")



