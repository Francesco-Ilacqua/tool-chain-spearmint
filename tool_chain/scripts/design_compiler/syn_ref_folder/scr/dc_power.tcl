source -echo -verbose ./scr/dc_setup.tcl

set MESH_SIZE "mesh8x8"

set_svf ${RESULTS_DIR}/${MESH_SIZE}/${DCRM_SVF_OUTPUT_FILE}

define_design_lib WORK -path ./WORK

read_ddc ${RESULTS_DIR}/${MESH_SIZE}/${DCRM_FINAL_DDC_OUTPUT_FILE}

source -echo -verbose ./scr/${DCRM_CONSTRAINTS_INPUT_FILE}

set ports_clock_root [filter_collection [get_attribute [get_clocks] sources] object_class==port]
group_path -name REGOUT -to [all_outputs] 
group_path -name REGIN -from [remove_from_collection [all_inputs] $ports_clock_root] 
group_path -name FEEDTHROUGH -from [remove_from_collection [all_inputs] $ports_clock_root] -to [all_outputs]

    set compile_clock_gating_through_hierarchy true 

set_max_leakage_power 0

set_fix_multiple_port_nets -all -buffer_constants

### SWITCHING ACTIVITY ROUTER_WH
#setting switching activity in input channels
set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock clk data_in[*]
set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock clk sg_in[*]
set_switching_activity -static_probability 0 -toggle_rate 0.0 -base_clock clk rst
set_switching_activity -static_probability 0.5 -toggle_rate 0.0 -base_clock clk thisnode[*]


##set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -period 1 genblk1.vcr/ips[*].ipc/channel_in[*]

#setting switching activity in input buffers: input writing
##set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -period 1  genblk1.vcr/ips[*].ipc/fb/push_data[*]
#setting switching activity in input buffers: output reading
##set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -period 1  genblk1.vcr/ips[*].ipc/fb/pop_data[*]

#setting switching activity in crossbar outputs
##set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -period 1  genblk1.vcr/xbr/xbr/ops[*].genblk1.out_mux/data_out[*]

#setting switching activity in output channels
##set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -period 1  genblk1.vcr/ops[*].opc/channel_out[*]

#echo "Ultra Run"
#compile_ultra -scan -gate_clock -retime -timing_high_effort_script

set_svf -off


#write_sdc -nosplit ${RESULTS_DIR}/${DCRM_FINAL_SDC_OUTPUT_FILE}

#set REPORTS_DIR ${REPORTS_DIR}/${RESULTS_SUBDIR}
#file mkdir ${REPORTS_DIR}

report_power -nosplit

#report_power -nosplit > ${REPORTS_DIR}/${DCRM_FINAL_POWER_REPORT}


