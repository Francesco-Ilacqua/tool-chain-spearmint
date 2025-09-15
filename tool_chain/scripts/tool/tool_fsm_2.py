import tool_thread as th 
import tool_checks 
import sys
import shutil
import os
import json
import threading
import time     
import logging
import re 
import tool_constants as c
import tool_exchange as tex
import fx_utils as fx

# Configurazione del logging
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s-fsm-%(levelname)s-%(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('execution.log', mode='w')  # Log anche su file
    ]
)

running_license = c.running_license
tool_list = c.tool_list
force_redo = c.force_redo
server_mode = c.server_mode
all_catapult_ready = c.all_catapult_ready
no_timeout = c.no_timeout

new_event=True

sys_args = sys.argv[1:]
if "force_redo" in sys_args:
    force_redo = True
if "server_mode" in sys_args:
    server_mode = True
if "all_catapult_ready" in sys_args:
    all_catapult_ready = True
if "no_timeout" in sys_args:
    no_timeout = True

def init_env():
    global running_license
    logging.info("Initializing environment...")
    th.init_thread(c.input_database_location, no_timeout)
    if all_catapult_ready:
        logging.info("All catapult tools set to ready.")
        th.all_change_status("catapult_ready")
    if True:
        th.all_change_status("end")

def save_database(file_name=c.input_database_location):
    #logging.info("Saving database...")
    with open(file_name, 'w') as json_file:
        json.dump(th.tool_db.json_data, json_file)
    #logging.info(f"Database saved to {file_name}")

def status_changer_by_index(index, status):
    logging.info(f"Changing status of index {index} to {status}")
    th.tool_db.json_data[index]["status"] = status

def next_status(tool):
    if tool == "catapult": return "DC_ext_ready"
    if tool == "DC_ext": return "innovus_ready"
    if tool == "innovus": return "end"

def infinite_loop():
    global new_event
    for tool in tool_list:
        for item in th.running_tasks[tool]:
            if tool == "catapult" and tool_checks.search_line(tool, th.tool_db.json_data[item], "solution/catapult.log", "could not schedule even with unlimited resources") == 0:
                logging.warning(f"Not enough resources for catapult on item {item}")
                th.tool_db.catapult_flush_higher_freq_by_index(item)
                th.tool_db.json_data[item]["tool_chain"]["status"] = "catapult_not_enought_resources"
                th.thread_terminal_kill(item)
            if tool == "catapult" and tool_checks.search_line(tool, th.tool_db.json_data[item], "log.log", "# Error: Design ") == 0:
                logging.warning(f"catapult '# Error: Design' : {item}")
                th.tool_db.catapult_flush_higher_freq_by_index(item)                
                th.tool_db.json_data[item]["tool_chain"]["status"] = "end"
                th.tool_db.json_data[item]["tool_chain"]["notes"] = "catapult : 'Error: Design'"
                th.tool_folder.touch_file(th.tool_folder.generic_tool_dir("catapult", th.tool_db.json_data[item], False )+"/design.error")
                th.thread_terminal_kill(item)
                th.tool_db.esport_spearmint_unique(th.tool_db.json_data[item])
            if tool == "catapult" and tool_checks.search_line(tool, th.tool_db.json_data[item], "solution/catapult.log", "# Error: go: error transforming design") == 0:
                logging.error(f"Catapult error on item {item}")
                th.tool_db.json_data[item]["tool_chain"]["status"] = "catapult_error"
                th.thread_terminal_kill(item)
            if tool_checks.check_by_code(tool, th.tool_db.json_data[item], tool + "_report.check"):
                new_event=True
                logging.info(f"Reporting status for tool {tool} on item {item}")
                report = {}
                i=0
                while report == {}:
                    report = tool_checks.generic_tool_report(tool, th.tool_db.json_data[item], True)
                    time.sleep(1)
                    i=i+1
                    logging.debug(f"generating report item:{item}, tool:{tool}, attempt:{i}, report:{report}")
                    if i>10:
                        break
                th.tool_db.json_data[item][tool+"_report"] = report
                th.tool_db.json_data[item][f"{tool}_report"]["time_end"] = time.time()
                th.tool_db.json_data[item][f"{tool}_report"]["from"] = "files"
                th.thread_terminal_kill(item)
                th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)
                th.tool_db.report_similar(item, tool, report)
                
                if (th.tool_db.json_data[item]["tool_chain"]["status"] == "end" ):
                    logging.info(f"Generating cache for item {item}")
                    error, msg = tex.generate_cache_file(input_file="", dict_data=th.tool_db.json_data[item])
                    logging.info(f"TEX: output: error:{error}, msg:{msg}")
                    if error==True:
                        logging.warning(f"faulty TEX generation, rollback to catapult on item : {item}")
                        th.tool_db.json_data[item]["tool_chain"]["status"] = "catapult_ready"
                    else:
                        th.tool_db.esport_spearmint_unique(th.tool_db.json_data[item])
                        logging.info(f"generated response with TSC")
            
            if os.path.exists("error_db_status"):
                logging.error("Error in database status detected.")
                report_all()
                os.remove("error_db_status")
            # if not no_timeout :
            #     logging.debug(f"Timeout status: {th.out_of_time()}")
            if not no_timeout:
                start_time = th.tool_db.json_data[item][f"{tool}_report"].get("time_start", -1)
                if start_time + c.timeout_max[tool] > time.time():
                    logging.warning(f" item {item}, has reached timeout {c.timeout_max[tool]}, on tool : {tool}")
                    th.tool_db.json_data[item]["tool_chain"]["status"] = "end"
                    th.tool_db.json_data[item]["tool_chain"]["notes"] = f"{tool} : timeout : {c.timeout_max[tool]}"
                    th.tool_folder.touch_file(th.tool_folder.generic_tool_dir(tool, th.tool_db.json_data[item], False )+"/timeout.error")
                    th.thread_terminal_kill(item)
                    th.tool_db.esport_spearmint_unique(th.tool_db.json_data[item])
                
def new_job():
    global new_event
    for tool in tool_list:
        if len(th.running_tasks[tool]) < running_license[tool]:
            new_index = th.index_finder_by_status(str(tool + "_ready"))
            # if there is a non-ended task
            if new_index is not None:
                new_event=True
                th.tool_db.json_data[new_index]["tool_chain"][f"{tool}_dir"] = th.tool_folder.generic_tool_dir( tool, th.tool_db.json_data[new_index], False)
                cache_report, status = load_cache_item( new_index, tool)
                if tool == "catapult" and tool_checks.check_by_code(tool, th.tool_db.json_data[new_index], "design.error"):
                    th.tool_db.json_data[new_index]["tool_chain"]["status"] = "end"
                    th.tool_db.json_data[new_index]["tool_chain"]["notes"] = "catapult : 'Error: Design'"
                    th.tool_db.esport_spearmint_unique(th.tool_db.json_data[new_index])
                    logging.warning(f"bad catapult design on {new_index} : {th.tool_db.json_data[new_index]}")
                if tool_checks.check_by_code(tool, th.tool_db.json_data[new_index], tool + "_report.check"):
                    logging.info(f"Skipping execution of {tool} for index {new_index}, report already exists.")
                    report = tool_checks.generic_tool_report(tool, th.tool_db.json_data[new_index], False)
                    th.tool_db.json_data[new_index][tool + "_report"] = report
                    th.tool_db.json_data[new_index][f"{tool}_report"]["from"] = "files"
                    th.tool_db.json_data[new_index]["tool_chain"]["status"] = next_status(tool)
                    item=new_index
                    temp_status = th.tool_db.json_data[item]["tool_chain"].get("status")
                    if temp_status == None:
                        logging.error(f"Undefined status in dict n: {item} : {th.tool_db.json_data[item]}")
                    if ( temp_status == "end" ):
                        logging.info(f"Generating cache for item {item}")
                        #tex.generate_cache_file(input_file="", dict_data=th.tool_db.json_data[item])
                        error, msg = tex.generate_cache_file(input_file="", dict_data=th.tool_db.json_data[item])
                        logging.info(f"TEX: output: error:{error}, msg:{msg}")
                        if error==True:
                            logging.warning(f"faulty TEX generation, rollback to catapult on item : {item}")
                            # TODO
                            th.tool_folder.check_killer(msg["tool"], th.tool_db.json_data[item])
                            th.tool_db.json_data[item]["tool_chain"]["status"] = "catapult_ready"
                            logging.info(f"cleaned faulty tool in item : {item}")
                        else:
                            th.tool_db.esport_spearmint_unique(th.tool_db.json_data[item])
                            logging.info(f"generated response with TSC")
                    if force_redo:
                        th.generic_thread(tool, new_index)
                ## an
                elif status:
                    th.tool_db.json_data[item][tool + "_report"] = cache_report
                    th.tool_db.json_data[new_index][f"{tool}_report"]["from"] = "cache"
                    th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)
                    logging.info(f"loaded from cache for item : {item}, status : {status}, report : {tool}, ")
                else:
                    #th.tool_folder.check_killer(tool, th.tool_db.json_data[new_index])
                    logging.info(f"Starting new job for {tool} on index {new_index}; data : {th.tool_db.json_data[new_index][tool]} ")
                    try:
                        th.tool_db.json_data[new_index][f"{tool}_report"]["time_start"] = time.time()
                    except KeyError:
                        th.tool_db.json_data[new_index][f"{tool}_report"] = { "time_start" : time.time()}
                    th.generic_thread(tool, new_index)
                    

def new_specific_job(tool, index):
    logging.info(f"Forcing execution of {tool} on index {index}")
    th.generic_thread(tool, index)

def report_all():
    logging.info("Extracting and saving reports for all items.")
    for item, dictionary in enumerate(th.tool_db.json_data):
        for tool in tool_list:
            report = tool_checks.generic_tool_report(tool, th.tool_db.json_data[item])
            th.tool_db.json_data[item][tool + "_report"] = report
            th.tool_db.json_data[item][tool + "_report"]["from"] = "files"
            
def load_cache_item( item, tool ):
    hash_name_item = tex.generate_db_name_cache(th.tool_db.json_data[item])                                 #generates name of cached file
    cache_path = os.path.join(c.cache_database_location, hash_name_item)
    if os.path.exists(cache_path):
        cache_data = fx.read_json(cache_path)
        if cache_data != None:
            if tool in c.trusted_tools:
                #th.tool_db[item]=cache_data
                for key, value in th.tool_db[item].items():
                    good=True
                    if key != "tool_chain" and ( "_report" not in key):
                        if value != cache_data[key]:
                            good=False
            report = cache_data.get(tool+"_report")
            logging.info(f"load cache : {good} : {report}")
            return report, good
    logging.info("cache not found")
    return "", False

def status_update():
    logging.info("Updating status of all tasks.")
    for tool in tool_list:
        for item in range(len(th.tool_db.json_data)):
            cache_report, status = load_cache_item( item, tool)
            if tool_checks.check_by_code(tool, th.tool_db.json_data[item], tool + "_report.check"):
                report = tool_checks.generic_tool_report(tool, th.tool_db.json_data[item], False)
                logging.info( f"generating report for : {item}, tool:{tool}, report:{report}")
                th.tool_db.json_data[item][tool + "_report"] = report
                th.tool_db.json_data[item][tool + "_report"]["from"] = "files"
                th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)
                if next_status(tool) == "end":
                    logging.info( f"generating cache for : {item}")
                    error, msg = tex.generate_cache_file(None, dict_data=th.tool_db.json_data[item])
                    if not error:
                        th.tool_db.esport_spearmint_unique(th.tool_db.json_data[item])
            elif status:
                th.tool_db.json_data[item][tool + "_report"] = cache_report
                th.tool_db.json_data[item][tool + "_report"]["from"] = "cache"
                th.tool_db.json_data[item]["tool_chain"]["status"] = next_status(tool)
                logging.info(f"loaded from cache for item : {item}, report : {tool}")
                if next_status(tool) == "end":
                    logging.info( f"generating cache for from cache: {item}")
                    error, msg = tex.generate_cache_file(None, dict_data=th.tool_db.json_data[item])
                    if not error:
                        th.tool_db.esport_spearmint_unique(th.tool_db.json_data[item])


def remove_ended_processes():
    logging.info("Removing ended processes.")
    for item in reversed(range(len(th.tool_db.json_data))):
        if th.tool_db.json_data[item]["tool_chain"]["status"] == "end":
            tex.generate_cache_file(None, dict_data=th.tool_db.json_data[item])
            th.tool_db.json_data.pop(item)
        elif "error" in th.tool_db.json_data[item]["tool_chain"]["status"]:
            tex.generate_cache_file(None, output_dir=c.failed_database_location, dict_data=th.tool_db.json_data[item])
            th.tool_db.json_data.pop(item)
            
def log_error_details(exception, filename='fsm_error.log'):
    with open(filename, 'a') as f:
        f.write(f"Error: {exception}\n")
        f.write(f"Occurred at line: {exception.__traceback__.tb_lineno}\n")
        f.write(f"Traceback: {exception}\n\n")
        
def main():
    global new_event
    lp, lp_time, lp_reset = 0, 1, 20
    logging.info("Main execution started.")
    init_env()
    status_update()
    report_all()
    save_database()
    th.tool_db.import_spearmint_2()
    #th.tool_db.esport_spearmint()
    while not ( th.running_task_end() and False ):
    
        if server_mode and lp == 0:
            #th.import_new_dbs(c.new_database_location, c.loadaded_database_location)
            th.tool_db.import_spearmint_2()
        infinite_loop()
        if not new_event:
            time.sleep(lp_time)
        new_job()
        if new_event:
            logging.info(f"Running tasks: {th.running_tasks}")
            logging.info(f"Task run end: {th.running_task_end()}")
            ss, sin = th.tool_db.statistics_status()
            logging.info(f" statistics of status in DB : {ss}")
            logging.info(f"spearmint id numbers of running items : {sin}")
            new_event=False
            save_database()
        lp=lp+1
        if lp == lp_reset:
            lp=0


if __name__ == "__main__":
    main()
