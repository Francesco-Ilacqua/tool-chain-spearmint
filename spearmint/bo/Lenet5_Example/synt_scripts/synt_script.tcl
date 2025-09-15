############################################################
## This file is generated automatically by Vivado HLS.
## Please DO NOT edit it.
## Copyright (C) 1986-2018 Xilinx, Inc. All Rights Reserved.
############################################################
file mkdir projects
cd projects
open_project lenet5_project
set_top top_nnet
add_files ../hls_src/top_nnet.cpp
add_files -tb ../hls_src/myproject_tb.cpp
open_solution "solution1"
#set_part {xc7z020clg484-1} -tool vivado
set_part "xc7z020clg484-1"
create_clock -period 16.35546875 -name default
csynth_design
pwd
exit
