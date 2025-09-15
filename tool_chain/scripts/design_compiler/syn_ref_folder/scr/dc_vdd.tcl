# low vth: ll
# reg vth: lr
set SAIF 1
#set SAIF 1
set BEHAV 1
#set BEHAV 0
set TLIB ll
# clock target frequency (MHz)
#if {$TLIB == "ll"} {
#  set FREQ 2000
#} else {
  set FREQ 1000
#}
set VDD 1.00
set CTRL 10
if {$CTRL == 00} {
  set RESULTS "results_beh${BEHAV}_saif${SAIF}_${TLIB}_${FREQ}MHz"
  set REPORTS "reports_beh${BEHAV}_saif${SAIF}_${TLIB}_${FREQ}MHz_${VDD}V"
} else {
  set RESULTS "results_beh${BEHAV}_saif${SAIF}_${TLIB}_${FREQ}MHz_${CTRL}"
    set REPORTS "reports_beh${BEHAV}_saif${SAIF}_${TLIB}_${FREQ}MHz_${CTRL}_${VDD}V"
}

if {$SAIF == "1"} {
  saif_map -start
}

source -echo -verbose ./scr/dc_setup.tcl

file mkdir ${REPORTS_DIR}/${REPORTS}
file mkdir ${RESULTS_DIR}/${RESULTS}

set_svf ${RESULTS_DIR}/${RESULTS}${DCRM_SVF_OUTPUT_FILE}

define_design_lib WORK -path ./WORK


#if you did analyze/elaborate steps already, read in the DDC file
#read_ddc ${RESULTS_DIR}/${RESULTS}/${DCRM_ELABORATED_DESIGN_DDC_OUTPUT_FILE}
read_ddc ${RESULTS_DIR}/${RESULTS}/${DCRM_FINAL_DDC_OUTPUT_FILE}


set target_library  {C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CORE_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CLK_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db
C28SOI_SC_12_CORE_LL_tt28_0.80V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CLK_LL_tt28_0.80V_0.00V_0.00V_0.00V_25C.db
}

#set target_lib_gates {C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db}
#set target_lib_clk {C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db}
#set target_library [concat $target_lib_clk $target_lib_gates]

set link_library {* C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CORE_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CLK_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db
C28SOI_SC_12_CORE_LL_tt28_0.80V_0.00V_0.00V_0.00V_25C.db \
C28SOI_SC_12_CLK_LL_tt28_0.80V_0.00V_0.00V_0.00V_25C.db \
dw_foundation.sldb}




#source -echo -verbose ./scr/${DCRM_CONSTRAINTS_INPUT_FILE}

#set ports_clock_root [filter_collection [get_attribute [get_clocks] sources] object_class==port]
#group_path -name REGOUT -to [all_outputs] 
#group_path -name REGIN -from [remove_from_collection [all_inputs] $ports_clock_root] 
#group_path -name FEEDTHROUGH -from [remove_from_collection [all_inputs] $ports_clock_root] -to [all_outputs]


### SWITCHING ACTIVITY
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
        read_saif -auto_map_names -input power/${DESIGN_NAME}_beh${BEHAV}_1GHz_${CTRL}.bsaif -instance_name tb_alexnet_reconfig/gbeh\.uut/umult -verbose
    }
    if {$BEHAV == "0"} {
        read_saif -auto_map_names -input power/${DESIGN_NAME}_beh${BEHAV}_1GHz_${CTRL}.bsaif -instance_name tb_alexnet_reconfig/gnbeh\.uut/umult -verbose
    }
  }
}



#set_target_library_subset  -top  {C28SOI_SC_12_CORE_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db C28SOI_SC_12_CLK_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db}
#set_operating_conditions -library  C28SOI_SC_12_CORE_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db:C28SOI_SC_12_CORE_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C

if  {$VDD == "1.00"} {
  set_local_link_library {C28SOI_SC_12_CORE_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db C28SOI_SC_12_CLK_LL_tt28_1.00V_0.00V_0.00V_0.00V_25C.db}
}
if  {$VDD == "0.90"} {
  set_local_link_library {C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db}
}
if  {$VDD == "0.80"} {
  set_local_link_library {C28SOI_SC_12_CORE_LL_tt28_0.80V_0.00V_0.00V_0.00V_25C.db C28SOI_SC_12_CLK_LL_tt28_0.80V_0.00V_0.00V_0.00V_25C.db}
}

report_timing -transition_time -nets -attributes -nosplit > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_TIMING_REPORT}


report_power -nosplit -hier > ${REPORTS_DIR}/${REPORTS}/${DCRM_FINAL_POWER_REPORT}

exit

