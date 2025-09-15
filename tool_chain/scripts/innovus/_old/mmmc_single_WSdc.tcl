# The file called ./netlist/${DESIGN_NAME}.sdc has to be generated from
# Synopsys Design Compiler with the command "write_sdc" at the end of the logic synthesis

#create_constraint_mode -name CONSTRAINTS -sdc_files [subst {./netlist/${DESIGN_NAME}.sdc}]
#create_constraint_mode -name CONSTRAINTS -sdc_files [subst {./netlist/v.sdc}]
#create_constraint_mode -name CONSTRAINTS -sdc_files [subst {./input/base/gate.dc.vhdl.sdc}]
#create_constraint_mode -name CONSTRAINTS -sdc_files [subst { ${INPUT_FOLDER}/${DESIGN_FOLDER}/${INPUT_DESIGN_TYPE}.sdc }]
#create_constraint_mode -name CONSTRAINTS -sdc_files [subst { $}]
#create_constraint_mode -name CONSTRAINTS -sdc_files [subst { /home/thesis/francesco.ilacqua/dse_thesis/hls_syn/catapult_syn_final/Catapult_conv2d_m4_v7_reconf_gautschi_inch4_outch4/conv2d_m4_v7_reconf.v1/rtl.v.dc.sdc }]



set INPUT_FOLDER "./input"
set DESIGN_FOLDER "test_DC"
set INPUT_DESIGN_TYPE "conv2d_m4_v10_reconf.mapped"

create_constraint_mode -name CONSTRAINTS -sdc_files [subst { ${INPUT_FOLDER}/${DESIGN_FOLDER}/${INPUT_DESIGN_TYPE}.sdc }]

set lib_base "/home/faculty-staff/mario.casu/luca_urbinati/"

set corner_clk_list [list]
set corner_clk_list [lappend corner_list "${lib_base}/C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.lib"]
set corner_clk_list [lappend corner_list "${lib_base}/C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.lib"]

set corner_list [list]
set corner_list [lappend corner_list "${lib_base}/C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.lib"]
set corner_list [lappend corner_list "${lib_base}/C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.lib"]

set corner_V [list]
set corner_V [lappend corner_V 0.9]
	
set corner_T [list]
set corner_T [lappend corner_V 25]
	
set i 0

set view_list [list]

foreach corner ${corner_list} {

	set V [lindex ${corner_V} ${i}]
	set T [lindex ${corner_T} ${i}]

	create_op_cond -name OPcondition${i} \
	-library_file [subst {${corner}}] \
	-P {1} -V [subst {${V}}] -T [subst {${T}}]

	create_op_cond -name OPconditionclk${i} \
	-library_file [subst {[lindex ${corner_clk_list} ${i}]}] \
	-P {1} -V [subst {${V}}] -T [subst {${T}}]

	# Use typical timing library file for this design
	create_library_set -name lib${i} \
	-timing [subst {${corner} [lindex ${corner_clk_list} ${i}]}]	

	create_delay_corner -name DELAYcorner${i} \
	-library_set lib${i}

	set view_list [lappend view_list "view${i}"]
	create_analysis_view -name view${i} \
	-delay_corner [subst {DELAYcorner${i}}] \
	-constraint_mode {CONSTRAINTS}

	incr i
}

set_analysis_view -setup [lindex ${view_list} 0] -hold [lindex ${view_list} 0]

#set_db cts_buffer_cells [get_attribute [get_lib_cells -regexp ".*DLY.*"] name]
set_db cts_inverter_cells [get_attribute [get_lib_cells -regexp ".*CLK_LL/.*CNIV.*"] name]
