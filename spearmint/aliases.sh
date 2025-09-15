echo "loaded aliases"

tmux set-option history-limit 10000

alias tc_launch="cd 2_table_man; source ./launch.sh"

alias tc_cleanup="cd ~/2_table_man; python3 scripts/tool/tool_chain_cleaner.py"

alias tc_refresh_aliases="source ~/2_table_man/aliases.sh; echo 'reload done'"

alias soft_tc="python3 scripts/tool/tool_fsm_2.py"