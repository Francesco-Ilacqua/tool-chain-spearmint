import subprocess
import tool_folder
import time

init_env = tool_folder.source_eda_tools()

delta_time = 0.5

def terminal_cata( candidate ):
    #here is created a new tmux session for a catapult run
    #print( candidate["main"]["INCH"] )
    cxx = candidate["main"]["CXX_NAME"]
 
    if "conv2d" in cxx: 
        acc_type = "conv"
    elif "fcmei" in cxx:
        acc_type = "dense"
    elif "dwconv" in cxx:
        acc_type = "dwconv"
    else:
        acc_type = "conv"
    
    stimuli = f"python3 /home/thesis/francesco.ilacqua/2_table_man/0_src/shared_folder_python_cxx/generate_stimuli.py -t {acc_type} -inch {candidate['main']['INCH']} -outch {candidate['main']['OUTCH']}"
    #print( stimuli )
    commands_bash = [
    "tmux new-session -d -s catapult_{}".format(candidate["tool_chain"]["index"]),
    "tmux send-keys -t catapult_{}:0 'cd ./{}' C-m".format(candidate["tool_chain"]["index"], tool_folder.generic_tool_dir("catapult", candidate)),
    "tmux send-keys -t catapult_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], stimuli),
    "tmux send-keys -t catapult_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], init_env),
    "tmux send-keys -t catapult_{}:0 'catapult -shell -f {} | tee log.log' C-m".format(candidate["tool_chain"]["index"], tool_folder.script_name("catapult", candidate)),
    "touch tmux.end"
]
    for command in commands_bash:
        time.sleep(delta_time)
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = process.communicate()
        if process.returncode != 0:
            # Print the error to the console
            print("Error output for command '{}':".format(command))
            print(err)
            # Raise an exception with the return code
            # raise subprocess.CalledProcessError(process.returncode, command)
        
def terminal_dce( candidate ):
    #here is created a new tmux session for a DC_ext run
    commands_bash = [
        "tmux new-session -d -s DC_ext_{}".format(candidate["tool_chain"]["index"]),
        "tmux send-keys -t DC_ext_{}:0 'cd ./{}' C-m".format(candidate["tool_chain"]["index"], tool_folder.generic_tool_dir("DC_ext", candidate)),
        "tmux send-keys -t DC_ext_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], init_env),
        "tmux send-keys -t DC_ext_{}:0 'dc_shell -f {} | tee log.log' C-m".format(candidate["tool_chain"]["index"], tool_folder.script_name("DC_ext", candidate)),
        "touch tmux.end"
    ]
    for command in commands_bash:
        time.sleep(delta_time)
        output = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # print("Output del command Bash '{}':".format(command))
        # print(output.stdout)

def terminal_inn( candidate ):
    #here is created a new tmux session for a innovus run
    commands_bash = [
        "tmux new-session -d -s innovus_{}".format(candidate["tool_chain"]["index"]),
        "tmux send-keys -t innovus_{}:0 'cd ./{}' C-m".format(candidate["tool_chain"]["index"], tool_folder.generic_tool_dir("innovus", candidate)),
        "tmux send-keys -t innovus_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], init_env),
        "tmux send-keys -t innovus_{}:0 'innovus -no_gui -file {} | tee log.log' C-m".format(candidate["tool_chain"]["index"], tool_folder.script_name("innovus", candidate)),
        "touch tmux.end"
    ]
    for command in commands_bash:
        time.sleep(delta_time)
        output = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # print("Output del command Bash '{}':".format(command))
        # print(output.stdout)

def terminal_kill_by_index(index):
    #this function kills s tmux session
    commands_bash = [
        "tmux kill-session -t *_{}".format(index)
    ]
    for command in commands_bash:
        time.sleep(delta_time)
        try:
            output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
            print("Output del command Bash '{}':".format(command))
            print(output.decode('utf-8'))
        except subprocess.CalledProcessError as e:
            print("Error executing command Bash '{}':".format(command))
            print(e.output.decode('utf-8'))

def terminal_kill_by_name(name):
    #kills a session by name
    commands_bash = [
        "tmux kill-session -t *{}".format(name)
    ]
    for command in commands_bash:
        output = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, text=True)
        # print("Output del command Bash '{}':".format(command))
        # print(output.stdout)

def terminal_kill_server():
    #kills the whole server (bad kills also tool_chain session)
    output = subprocess.run("tmux kill-server", shell=True, check=True, stdout=subprocess.PIPE, text=True)

def terminal_clean_all():
    #kills all session expet, the one of the tool_chain
    session_to_keep = "tool_chain"
    try:
        # Get a list of tmux sessions
        sessions = subprocess.check_output(["tmux", "list-sessions", "-F", "#{session_name}"]).decode("utf-8").splitlines()
        
        # Iterate through the sessions
        for session in sessions:
            # Check if the session is not the one to keep
            if session != session_to_keep:
                # Kill the session
                subprocess.Popen(["tmux", "kill-session", "-t", session]).communicate()
                print("Session '{}' closed.".format(session))
    except subprocess.CalledProcessError as e:
        pass
        # print("Error: {}".format(e))

def tmux_ls_to_running_tasks():
    #returns a dictionary of all the running tasks
    running_tasks = { "catapult": [], "DC_ext": [], "innovus": [] }
    completed_process = subprocess.run("tmux ls", shell=True, check=True, stdout=subprocess.PIPE)
    decoded_output = completed_process.stdout.decode('utf-8')
    decoded_output = decoded_output.splitlines()
    for line in decoded_output:
        content = line.split(':')[0]
        content = content.split('_')
        if content[0] == "catapult": running_tasks["catapult"].append(int(content[1]))
        if content[0] == "DC" or content[0] == "ext": running_tasks["DC_ext"].append(int(content[2]))
        if content[0] == "innovus": running_tasks["innovus"].append(int(content[1]))
    return running_tasks

# terminal_cata(20, )
#print(tmux_ls_to_running_tasks())