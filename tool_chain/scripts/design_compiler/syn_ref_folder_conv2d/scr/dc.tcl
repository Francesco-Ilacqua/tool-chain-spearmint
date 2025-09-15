# low vth: ll
# reg vth: lr
set SAIF 1
#set SAIF 1
set BEHAV 1
#set BEHAV 0
set TLIB ll

# CAMBIARE: position of the rtl files to synthetize
set RTL_DIR ref

# CAMBIARE
set MAX_IN_CH 4
set MAX_OUT_CH 4

set MODULE_TYPE ref
set MUL_NAME ref

#set kind nopipe_100
#set kind nopipe_${FREQ}
set sdc_en 1

#1)
set OPTIONS ccsrdy_ultraareahigheff
#2)
#set OPTIONS ccsrdy_boundopt_ungrarea
#3)
#set OPTIONS ccsrdy_compile

# CAMBIARE
set FREQ 100
set kind wpipe_
append kind $FREQ
set RETIMING 0

# CAMBIARE
set RESULTS "results_${MODULE_TYPE}_${OPTIONS}_ret${RETIMING}_saif${SAIF}_${TLIB}_${FREQ}MHz_${kind}_sdc${sdc_en}_noconst_v2"
set REPORTS "reports_${MODULE_TYPE}_${OPTIONS}_ret${RETIMING}_saif${SAIF}_${TLIB}_${FREQ}MHz_${kind}_sdc${sdc_en}_noconst_v2"

if {$SAIF == "1"} {
  saif_map -start
}

source -echo -verbose ./scr/dc_setup.tcl

file mkdir ${REPORTS_DIR}/${REPORTS}
file mkdir ${RESULTS_DIR}/${RESULTS}

set_svf ${RESULTS_DIR}/${RESULTS}${DCRM_SVF_OUTPUT_FILE}

define_design_lib WORK -path ./WORK

analyze -autoread ${RTL_SOURCE_FILES}
# CAMBIARE
#elaborate ${DESIGN_NAME} -param behav=>$BEHAV
elaborate ${DESIGN_NAME}

write -hierarchy -format ddc -output ${RESULTS_DIR}/${RESULTS}/${DCRM_ELABORATED_DESIGN_DDC_OUTPUT_FILE}

#if you did analyze/elaborate steps already, read in the DDC file
read_ddc ${RESULTS_DIR}/${RESULTS}/${DCRM_ELABORATED_DESIGN_DDC_OUTPUT_FILE}

#const disable
source -echo -verbose ./scr/${DCRM_CONSTRAINTS_INPUT_FILE}

set ports_clock_root [filter_collection [get_attribute [get_clocks] sources] object_class==port]
group_path -name REGOUT -to [all_outputs] 
group_path -name REGIN -from [remove_from_collection [all_inputs] $ports_clock_root] 
group_path -name FEEDTHROUGH -from [remove_from_collection [all_inputs] $ports_clock_root] -to [all_outputs]

set compile_clock_gating_through_hierarchy true

set_max_leakage_power 0

set_fix_multiple_port_nets -all -buffer_constants

### SWITCHING ACTIVITY SW
#setting switching activity in input channels
#set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock ck d_r_i[*]
#set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock ck d_n_i[*]
#set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock ck d_s_i[*]
#set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock ck d_w_i[*]
#set_switching_activity -static_probability 0.5 -toggle_rate 0.5 -base_clock ck d_e_i[*]
#set_switching_activity -static_probability 0.0 -toggle_rate 0.0 -base_clock ck rst_n
if {$SAIF == "1"} {
  if {$FREQ == 2000} {
    if {$BEHAV == "1"} {
        read_saif -auto_map_names -input power/${DESIGN_NAME}_beh${BEHAV}.bsaif -instance_name tb_alexnet_reconfig/gbeh\.uut/umult -verbose
    }
    if {$BEHAV == "0"} {
        read_saif -auto_map_names -input power/${DESIGN_NAME}_beh${BEHAV}.bsaif -instance_name tb_alexnet_reconfig/gnbeh\.uut/umult -verbose
    }
  } else {
    if {$BEHAV == "1"} {
        read_saif -auto_map_names -input power/${DESIGN_NAME}_beh${BEHAV}_1GHz_00.bsaif -instance_name tb_alexnet_reconfig/gbeh\.uut/umult -verbose
    }
    if {$BEHAV == "0"} {
        read_saif -auto_map_names -input power/${DESIGN_NAME}_beh${BEHAV}_1GHz_00.bsaif -instance_name tb_alexnet_reconfig/gnbeh\.uut/umult -verbose
    }
  }
}


if {$RETIMING == "1"} {
  set_optimize_registers
}


if {$sdc_en == "1"} {
  read_sdc $cata_files/rtl.vhdl.dc.sdc 

}
# CAMBIARE
#echo "Ultra Run"
#compile_ultra -scan -gate_clock -retime -timing_high_effort_script
# enable or disable clock gating
#compile -map_effort high -exact_map
#compile -map_effort high -exact_map -boundary_optimization -area_effort none
#compile_ultra -retime
#compile_ultra -timing_high_effort_script
#compile -map_effort high -gate_clock -exact_map
compile_ultra
# LUCA
#1)
#################################################################compile_ultra -area_high_effort_script
#2)
#compile -map_effort high -gate_clock -exact_map -boundary_optimization -auto_ungroup area
#3)
#compile -map_effort high -exact_map

#write -format ddc -hierarchy -output ${RESULTS_DIR}/${DCRM_COMPILE_ULTRA_DDC_OUTPUT_FILE}
write -format ddc -hierarchy -output ${RESULTS_DIR}/${RESULTS}/${DCRM_COMPILE_HIERARCHICAL_DDC_OUTPUT_FILE}

set_svf -off

write -format ddc -hierarchy -output ${RESULTS_DIR}/${RESULTS}/${DCRM_FINAL_DDC_OUTPUT_FILE}
write -f verilog -hierarchy -output ${RESULTS_DIR}/${RESULTS}/${DCRM_FINAL_VERILOG_OUTPUT_FILE}

write_sdc -nosplit ${RESULTS_DIR}/${RESULTS}/${DCRM_FINAL_SDC_OUTPUT_FILE}


report_qor > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_QOR_REPORT}
report_timing -transition_time -nets -attributes -nosplit > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_TIMING_REPORT}

report_area -nosplit -hier > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_AREA_REPORT}

report_power -nosplit -hier > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_POWER_REPORT}
report_clock_gating -nosplit > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_CLOCK_GATING_REPORT}

# flatten SNPS clock gating cells
set power_cg_flatten true

#ungroup and flatten everything for PrimeTime SI
ungroup -all -flatten -force

write -format ddc -hierarchy -output ${RESULTS_DIR}/${RESULTS}/${DCRM_COMPILE_FLAT_DDC_OUTPUT_FILE}

exit
