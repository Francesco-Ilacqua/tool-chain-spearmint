
pwd
alias tc_server_mode="source /home/thesis/francesco.ilacqua/2_table_man/launch.sh"
cd /home/thesis/francesco.ilacqua/2_table_man/

tmux kill-server

# Chiudi la sessione di tmux per tool_chain
#tmux kill-session -t tool_chain

# Chiudi la sessione di tmux per tool_exchange
#tmux kill-session -t tool_exchange

# con questa ammazzi tutti i tmux con catapult, dc, nnovus in un colpo
tmux list-sessions | grep -E 'catapult|DC_ext|innovus' | cut -d':' -f1 | xargs -I {} tmux kill-session -t {}

#resetting base database
#cp ./scripts/tables/database_blank.json ./scripts/tables/database.json
echo "[]" > ./scripts/tables/database.json

##cleaning request and response folders
#rm -r scripts/tables/loaded/*
#rm -r scripts/tables/new/*
rm -r scripts/tables/request/*
rm -r scripts/tables/response/*

mkdir scripts/tables/loading_old
mkdir scripts/tables/loaded_old

rm scripts/tables/SYNC/*

#rm -r scripts/tables/failed/*
mv scripts/tables/loading/* scripts/tables/loading_old
mv scripts/tables/loaded/* scripts/tables/loaded_old

echo "[]" > /home/thesis/francesco.ilacqua/2_table_man/scripts/tables/uploaded_response_list.json

# Crea la sessione di tmux per tool_chain e avvia lo script tool_fsm.py
tmux new-session -d -s tool_chain 'python3 scripts/tool/tool_fsm_2.py | tee fsm.log; read -p "don t forget to say hello"'

# Crea la sessione di tmux per tool_exchange e avvia lo script tool_exchange.py
#tmux new-session -d -s tool_exchange 'python3 scripts/tool/tool_exchange.py'

#tmux new-session -d -s tool_sync_client 'python3 scripts/tool/tool_sync_client.py'

tmux attach -t tool_chain

