session="cata"
n=1
tmux new-session -d -s ${session}_$n

tmux send-keys -t ${session}_$n:0 'echo ciao1' C-m
tmux send-keys -t ${session}_$n:0 'echo cata1' C-m

#tmux kill-session -t $session

session="dce"
tmux new-session -d -s $session

tmux send-keys -t $session:0 'echo ciao2' C-m
tmux send-keys -t $session:0 'echo dce' C-m

#tmux kill-session -t $session


session="inn"
tmux new-session -d -s $session

tmux send-keys -t $session:0 'echo ciao3' C-m
tmux send-keys -t $session:0 'echo cata' C-m

tmux kill-session -t $session

