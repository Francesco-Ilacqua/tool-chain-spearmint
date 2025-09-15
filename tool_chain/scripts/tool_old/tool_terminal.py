import subprocess
import tool_folder

init_env = tool_folder.source_eda_tools()


def terminal_cata( candidate ):
	
    commands_bash = [
    "tmux new-session -d -s catapult_{}".format(candidate["tool_chain"]["index"]),
    "tmux send-keys -t catapult_{}:0 'cd ./{}' C-m".format(candidate["tool_chain"]["index"], tool_folder.generic_tool_dir("catapult", candidate)),
    "tmux send-keys -t catapult_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], init_env),
    "tmux send-keys -t catapult_{}:0 'catapult -shell -f {} > log.log' C-m".format(candidate["tool_chain"]["index"], tool_folder.script_name("catapult", candidate))
]

    for command in commands_bash:
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = process.communicate()

        if process.returncode != 0:
            # Print the error to the console
            print("Error output for command '{}':".format(command))
            print(err)

            # Raise an exception with the return code
            raise subprocess.CalledProcessError(process.returncode, command)
        
def terminal_dce( candidate ):
    commands_bash = [
        "tmux new-session -d -s DC_ext_{}".format(candidate["tool_chain"]["index"]),
        "tmux send-keys -t DC_ext_{}:0 'cd ./{}' C-m".format(candidate["tool_chain"]["index"], tool_folder.generic_tool_dir("DC_ext", candidate)),
        "tmux send-keys -t DC_ext_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], init_env),
        "tmux send-keys -t DC_ext_{}:0 'dc_shell -f {} > log.log' C-m".format(candidate["tool_chain"]["index"], tool_folder.script_name("DC_ext", candidate))
    ]
    for command in commands_bash:
        output = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # print("Output del command Bash '{}':".format(command))
        # print(output.stdout)

def terminal_inn( candidate ):
    commands_bash = [
        "tmux new-session -d -s innovus_{}".format(candidate["tool_chain"]["index"]),
        "cd 3_innovus/{}/{}/{}".format(candidate["tool_chain"]["index"], tool_folder.generic_tool_dir("innovus", candidate)),
        "tmux send-keys -t innovus_{}:0 '{}' C-m".format(candidate["tool_chain"]["index"], init_env),
        "tmux send-keys -t innovus_{}:0 'innovus -file {} > log.log' C-m".format(candidate["tool_chain"]["index"], tool_folder.script_name("innovus", candidate))
    ]
    for command in commands_bash:
        output = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # print("Output del command Bash '{}':".format(command))
        # print(output.stdout)

def terminal_kill_by_index(index):
    commands_bash = [
        "tmux kill-session -t *_{}".format(index)
    ]
    for command in commands_bash:
        try:
            output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
            print("Output del command Bash '{}':".format(command))
            print(output.decode('utf-8'))
        except subprocess.CalledProcessError as e:
            print("Error executing command Bash '{}':".format(command))
            print(e.output.decode('utf-8'))

def terminal_kill_by_name(name):
    commands_bash = [
        "tmux kill-session -t *{}".format(name)
    ]
    for command in commands_bash:
        output = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, text=True)
        # print("Output del command Bash '{}':".format(command))
        # print(output.stdout)

def terminal_kill_server():
    output = subprocess.run("tmux kill-server", shell=True, check=True, stdout=subprocess.PIPE, text=True)

def terminal_clean_all():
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

def terminal_ls():
    output = subprocess.run("tmux ls", shell=True, check=True, stdout=subprocess.PIPE, text=True)
    # print("Output del command Bash '{}':".format(command))
    # print(output.stdout)
    return output.stdout

# terminal_cata(20, )
# print(terminal_ls())

