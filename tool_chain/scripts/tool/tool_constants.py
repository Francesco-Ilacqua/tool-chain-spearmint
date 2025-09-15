import os

#defines the maximum running licenses for each tool
running_license = { 'catapult': 10, 'DC_ext': 5, 'innovus': 11 }
#sourceing script
#source_eda_tools = "source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools.sh"
source_eda_tools = "source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools_new.sh"

#debugging flag:
debugging = 0

#forces redo of each tool
force_redo = False

server_mode = True

all_catapult_ready = False

no_timeout = False


#tool_list
tool_list = "catapult", "DC_ext", "innovus"
tool_list_next = "catapult", "DC_ext", "innovus", "end"

trusted_tools = [ "DC_ext", "innovus" ]

tool_number = { 'catapult': 0, 'DC_ext': 1, 'innovus': 2 }

time_max = { 'catapult': 2000, 'DC_ext': 2000, 'innovus': 4320}

timeout_max = { 'catapult': 60*60*24, 'DC_ext': 60*60*24, 'innovus': 60*60*24}

sub_tool_list = { 'catapult': ["main", "catapult"], 
                  'DC_ext': ["main", "catapult", "DC_ext"],
                  'innovus': ["main", "catapult", "DC_ext", "innovus"] }


acc_filter = "conv"

#server mode
server_url = "http://gandalf.polito.it:8001"

starting_iteration=617

# FOLDERS
#input database location
input_database_location = './scripts/tables/database.json'
backup_database_location = './scripts/tables/database_bkp.json'
# request folder
request_database_location = './scripts/tables/request'
# reqeust done, here tool_exchange places done requests, that are already evaluated
request_done_database_location = './scripts/tables/request_done'
#folder to look for new database for the fsm script : basically here searches for new dbs to try
new_database_location = './scripts/tables/loading'
#loaded database location here are dbs, which are feed inside the fsm
loadaded_database_location = './scripts/tables/loaded'
# cache db location, basically points to cache folder where already evaluated dbs are
cache_database_location = './scripts/tables/cache'
# failed dbs, solution which are failed, 
failed_database_location = './scripts/tables/failed'
#response database location
response_database_location = './scripts/tables/response'
#output database location
output_database_location = './scripts/tables/database.json'
# sync folder for experiments on tgrs
sync_folder = "./scripts/tables/sync"
done_sync_folder = "./scripts/tables/sync_done"
#working directory
working_directory_location = os.getcwd()

uploaded_response_list_PATH="./scripts/tables/uploaded_response_list.json"

