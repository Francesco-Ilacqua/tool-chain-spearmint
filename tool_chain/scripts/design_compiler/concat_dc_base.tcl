# low vth: ll
# reg vth: lr
set SAIF $saif_en
#set SAIF 1
set BEHAV 1
#set BEHAV 0
set TLIB ll

# CAMBIARE: position of the rtl files to synthetize
set RTL_DIR ref

# CAMBIARE
set MAX_IN_CH $INCH
set MAX_OUT_CH $OUTCH


set MUL_NAME $MUL_LIST
#set CXX_NAME conv2d_m4_v10_reconf
set MODULE_TYPE ${CXX_NAME}_${MUL_NAME}_inch${INCH}_outch${OUTCH}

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

set RETIMING 1

# CAMBIARE
#set RESULTS "results_${MODULE_TYPE}_${OPTIONS}_ret${RETIMING}_saif${SAIF}_${TLIB}_${FREQ}MHz_${kind}_sdc${sdc_en}_noconst_v2"
#set REPORTS "reports_${MODULE_TYPE}_${OPTIONS}_ret${RETIMING}_saif${SAIF}_${TLIB}_${FREQ}MHz_${kind}_sdc${sdc_en}_noconst_v2"

set RESULTS "results_"
set REPORTS "reports_"

if {$SAIF == "1"} {
  saif_map -start
}

#set root_path
#set path_cata  catapult_syn_final/Catapult_${MODULE_TYPE}/${CXX_NAME}.v1
set path_cata   solution/sol_name/${CXX_NAME}.v1

set path_ [pwd]/../../../../$catapult_path/$path_cata


set rtl_ $netlist_DCE
set sdc_  $rtl_.dc.sdc
set saif_ switching_vhdl/base.saif


##########################################################################################
# Variables common to all RM scripts
# Script: common_setup.tcl
# Version: D-2010.03 (March 29, 2010)
# Copyright (C) 2007-2010 Synopsys, Inc. All rights reserved.
##########################################################################################

##########################################
#Ted's changes
#-src path not relative
#-tsmc library path not relative
#-dont_use.tcl is written by me, based on the tsmc library release notes
##########################################

# CAMBIARE
set DESIGN_NAME                    $CXX_NAME  ;#  The name of the top-level design

# CAMBIARE
#set DESIGN_REF_DATA_PATH          "/home/faculty-staff/mario.casu/work/deeplearning/reconfig_multiplier/"  ;
set DESIGN_REF_DATA_PATH           "/home/faculty-staff/mario.casu/luca_urbinati/"  ;
                                       #  Absolute path prefix variable for library/design data.
                                       #  Use this variable to prefix the common absolute path to 
                                       #  the common variables defined below.
                                       #  Absolute paths are mandatory for hierarchical RM flow.

##########################################################################################
# Hierarchical Flow Design Variables
##########################################################################################

set HIERARCHICAL_DESIGNS           "" ;# List of hierarchical block design names "DesignA DesignB" ...
set HIERARCHICAL_CELLS             "" ;# List of hierarchical block cell instance names "u_DesignA u_DesignB" ...

##########################################################################################
# Library Setup Variables
##########################################################################################

# For the following variables, use a blank space to separate multiple entries
# Example: set TARGET_LIBRARY_FILES "lib1.db lib2.db lib3.db"

# CAMBIARE
if {$TLIB == "ll"} {
  #set ADDITIONAL_SEARCH_PATH        "/software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CORE_LL@2.2@20131004.0/libs \
    #                                 /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CLK_LL@2.2@20131004.0/libs" ;
  set ADDITIONAL_SEARCH_PATH        "/home/faculty-staff/mario.casu/luca_urbinati/" ;

  set TARGET_LIBRARY_FILES          "C28SOI_SC_12_CORE_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db \
                                     C28SOI_SC_12_CLK_LL_tt28_0.90V_0.00V_0.00V_0.00V_25C.db" ;
  set MIN_LIBRARY_FILES             "C28SOI_SC_12_CORE_LL_ss28_0.90V_0.00V_0.00V_0.00V_125C.db C28SOI_SC_12_CORE_LL_ff28_0.90V_0.00V_0.00V_0.00V_m40C.db \
                                     C28SOI_SC_12_CLK_LL_ss28_0.90V_0.00V_0.00V_0.00V_125C.db C28SOI_SC_12_CLK_LL_ff28_0.90V_0.00V_0.00V_0.00V_m40C.db" ;
} else {
  set ADDITIONAL_SEARCH_PATH        "/software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CORE_LR@2.0@20130411.0/libs \
                                     /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CLK_LR@2.1@20130621.0/libs"  ;#  Additional search path to be added to the default search path
  set TARGET_LIBRARY_FILES          "C28SOI_SC_12_CORE_LR_tt28_0.90V_25C.db \
                                     C28SOI_SC_12_CLK_LR_tt28_0.90V_25C.db"  ;#  Target technology logical libraries
  set MIN_LIBRARY_FILES            "C28SOI_SC_12_CORE_LR_ss28_0.90V_125C.db C28SOI_SC_12_CORE_LR_ff28_0.90V_m40C.db \
                                    C28SOI_SC_12_CLK_LR_ss28_0.90V_125C.db C28SOI_SC_12_CLK_LR_ff28_0.90V_m40C.db"  ;#  List of max min library pairs "max1 min1 max2 min2 max3 min3"...
}
set ADDITIONAL_LINK_LIB_FILES     ""  ;#  Extra link logical libraries not included in TARGET_LIBRARY_FILES


set MW_REFERENCE_LIB_DIRS         ""  ;#  Milkyway reference libraries (include IC Compiler ILMs here)

set MW_REFERENCE_CONTROL_FILE     ""  ;#  Reference Control file to define the MW ref libs

set TECH_FILE                     ""  ;#  Milkyway technology file
set MAP_FILE                      ""  ;#  Mapping file for TLUplus
set TLUPLUS_MAX_FILE              ""  ;#  Max TLUplus file
set TLUPLUS_MIN_FILE              ""  ;#  Min TLUplus file


set MW_POWER_NET                "vdd" ;#
set MW_POWER_PORT               "vdd" ;#
set MW_GROUND_NET               "VSS" ;#
set MW_GROUND_PORT              "VSS" ;#

set MIN_ROUTING_LAYER            "M1"   ;# Min routing layer
set MAX_ROUTING_LAYER            "M7"   ;# Max routing layer

set LIBRARY_DONT_USE_FILE        "dont_use.tcl"   ;# Tcl file with library modifications for dont_use

##########################################################################################
# Multi-Voltage Common Variables
#
# Define the following MV common variables for the RM scripts for multi-voltage flows.
# Use as few or as many of the following definitions as needed by your design.
##########################################################################################

set PD1                          ""           ;# Name of power domain/voltage area  1
set PD1_CELLS                    ""           ;# Instances to include in power domain/voltage area 1
set VA1_COORDINATES              {}           ;# Coordinates for voltage area 1
set MW_POWER_NET1                "vdd1"       ;# Power net for voltage area 1
set MW_POWER_PORT1               "vdd"        ;# Power port for voltage area 1

set PD2                          ""           ;# Name of power domain/voltage area  2
set PD2_CELLS                    ""           ;# Instances to include in power domain/voltage area 2
set VA2_COORDINATES              {}           ;# Coordinates for voltage area 2
set MW_POWER_NET2                "vdd2"       ;# Power net for voltage area 2
set MW_POWER_PORT2               "vdd"        ;# Power port for voltage area 2

set PD3                          ""           ;# Name of power domain/voltage area  3
set PD3_CELLS                    ""           ;# Instances to include in power domain/voltage area 3
set VA3_COORDINATES              {}           ;# Coordinates for voltage area 3
set MW_POWER_NET3                "vdd3"       ;# Power net for voltage area 3
set MW_POWER_PORT3               "vdd"        ;# Power port for voltage area 3

set PD4                          ""           ;# Name of power domain/voltage area  4
set PD4_CELLS                    ""           ;# Instances to include in power domain/voltage area 4
set VA4_COORDINATES              {}           ;# Coordinates for voltage area 4
set MW_POWER_NET4                "vdd4"       ;# Power net for voltage area 4
set MW_POWER_PORT4               "vdd"        ;# Power port for voltage area 4

set PD5                          ""           ;# Name of power domain/voltage area  4
set PD5_CELLS                    ""           ;# Instances to include in power domain/voltage area 4
set VA5_COORDINATES              {}           ;# Coordinates for voltage area 4
set MW_POWER_NET5                "gnds"       ;# Power net for voltage area 4
set MW_POWER_PORT5               "gnds"        ;# Power port for voltage area 4

set PD6                          ""           ;# Name of power domain/voltage area  4
set PD6_CELLS                    ""           ;# Instances to include in power domain/voltage area 4
set VA6_COORDINATES              {}           ;# Coordinates for voltage area 4
set MW_POWER_NET5                "vdds"       ;# Power net for voltage area 4
set MW_POWER_PORT5               "vdds"        ;# Power port for voltage area 4

#################################################################################
# Design Compiler Reference Methodology Filenames Setup
# Script: dc_setup_filenames.tcl
# Version: D-2010.03 (March 29, 2010)
# Copyright (C) 2007-2010 Synopsys, Inc. All rights reserved.
#################################################################################

#################################################################################
# Use this file to customize the filenames used in the Design Compiler
# Reference Methodology scripts.  This file is designed to be sourced at the
# beginning of the dc_setup.tcl file after sourcing the common_setup.tcl file.
#
# Note that the variables presented in this file depend on the type of flow
# selected when generating the reference methodology files.
#
# Example.
#    If you set DFT flow as FALSE, you will not see DFT related filename
#    variables in this file.
#
# When reusing this file for different flows or newer release, ensure that
# all the required filename variables are defined.  One way to do this is
# to source the default dc_setup_filenames.tcl file and then override the
# default settings as needed for your design.
#
# The default values are backwards compatible with older
# Design Compiler Reference Methodology releases.
#
# Note: Care should be taken when modifying the names of output files
#       that are used in other scripts or tools.
#################################################################################

#################################################################################
# General Flow Files
#################################################################################

##########################
# Milkyway Library Names #
##########################

set DCRM_MW_LIBRARY_NAME				${DESIGN_NAME}_LIB
set DCRM_FINAL_MW_CEL_NAME				${DESIGN_NAME}_DCT

###############
# Input Files #
###############

set DCRM_SDC_INPUT_FILE					${DESIGN_NAME}.sdc
set DCRM_CONSTRAINTS_INPUT_FILE				${DESIGN_NAME}.constraints.tcl

###########
# Reports #
###########

set DCRM_FINAL_QOR_REPORT				    qor.rpt
set DCRM_FINAL_TIMING_REPORT				timing.rpt
set DCRM_FINAL_AREA_REPORT				  area.rpt
set DCRM_FINAL_POWER_REPORT				  power.rpt
set DCRM_FINAL_CLOCK_GATING_REPORT	clock_gating.rpt

################
# Output Files #
################

set DCRM_ELABORATED_DESIGN_DDC_OUTPUT_FILE 		${DESIGN_NAME}.elab.ddc
set DCRM_COMPILE_ULTRA_DDC_OUTPUT_FILE			${DESIGN_NAME}.compile_ultra.ddc
set DCRM_FINAL_DDC_OUTPUT_FILE				${DESIGN_NAME}.mapped.ddc
set DCRM_FINAL_VERILOG_OUTPUT_FILE			${DESIGN_NAME}.mapped.v
set DCRM_FINAL_SDC_OUTPUT_FILE				${DESIGN_NAME}.mapped.sdc

set DCRM_COMPILE_HIERARCHICAL_DDC_OUTPUT_FILE           ${DESIGN_NAME}.compile_hierarchical.ddc
set DCRM_COMPILE_FLAT_DDC_OUTPUT_FILE                   ${DESIGN_NAME}.compile_flat.ddc


#################################################################################
# DCT Flow Files
#################################################################################

###################
# DCT Input Files #
###################

set DCRM_DCT_DEF_INPUT_FILE				${DESIGN_NAME}.def
set DCRM_DCT_FLOORPLAN_INPUT_FILE			${DESIGN_NAME}.fp
set DCRM_DCT_PHYSICAL_CONSTRAINTS_INPUT_FILE		${DESIGN_NAME}.physical_constraints.tcl


###############
# DCT Reports #
###############

set DCRM_DCT_PHYSICAL_CONSTRAINTS_REPORT		physical_constraints.rpt

set DCRM_DCT_FINAL_CONGESTION_REPORT			mapped.congestion.rpt
set DCRM_DCT_FINAL_CONGESTION_MAP_OUTPUT_FILE		mapped.congestion_map.png
set DCRM_DCT_FINAL_CONGESTION_MAP_WINDOW_OUTPUT_FILE	congestion_map_window.png

####################
# DCT Output Files #
####################

set DCRM_DCT_FLOORPLAN_OUTPUT_FILE			${DESIGN_NAME}.fp

set DCRM_DCT_FINAL_FLOORPLAN_OUTPUT_FILE		${DESIGN_NAME}.mapped.fp
set DCRM_DCT_FINAL_SPEF_OUTPUT_FILE			${DESIGN_NAME}.mapped.spef
set DCRM_DCT_FINAL_SDF_OUTPUT_FILE			${DESIGN_NAME}.mapped.sdf


#################################################################################
# DFT Flow Files
#################################################################################

###################
# DFT Input Files #
###################

set DCRM_DFT_SIGNAL_SETUP_INPUT_FILE			${DESIGN_NAME}.dft_signal_defs.tcl

###############
# DFT Reports #
###############

set DCRM_DFT_DRC_CONFIGURED_SUMMARY_REPORT		${DESIGN_NAME}.dft_drc_configured_summary.rpt
set DCRM_DFT_DRC_CONFIGURED_VERBOSE_REPORT		${DESIGN_NAME}.dft_drc_configured.rpt
set DCRM_DFT_SCAN_CONFIGURATION_REPORT			${DESIGN_NAME}.scan_config.rpt
set DCRM_DFT_PREVIEW_CONFIGURATION_REPORT		${DESIGN_NAME}.report_dft_insertion_config.preview_dft.rpt
set DCRM_DFT_PREVIEW_DFT_SUMMARY_REPORT			${DESIGN_NAME}.preview_dft_summary.rpt
set DCRM_DFT_PREVIEW_DFT_ALL_REPORT			${DESIGN_NAME}.preview_dft.rpt

set DCRM_DFT_FINAL_SCAN_PATH_REPORT			${DESIGN_NAME}.mapped.scanpath.rpt
set DCRM_DFT_DRC_FINAL_REPORT				${DESIGN_NAME}.mapped.dft_drc_inserted.rpt
set DCRM_DFT_FINAL_SCAN_COMPR_SCAN_PATH_REPORT		${DESIGN_NAME}.mapped.scanpath.scan_compression.rpt
set DCRM_DFT_DRC_FINAL_SCAN_COMPR_REPORT		${DESIGN_NAME}.mapped.dft_drc_inserted.scan_compression.rpt
set DCRM_DFT_FINAL_CHECK_SCAN_DEF_REPORT		${DESIGN_NAME}.mapped.check_scan_def.rpt
set DCRM_DFT_FINAL_DFT_SIGNALS_REPORT			${DESIGN_NAME}.mapped.dft_signals.rpt

####################
# DFT Output Files #
####################

set DCRM_DFT_FINAL_SCANDEF_OUTPUT_FILE			${DESIGN_NAME}.mapped.scandef
set DCRM_DFT_FINAL_EXPANDED_SCANDEF_OUTPUT_FILE		${DESIGN_NAME}.mapped.expanded.scandef
set DCRM_DFT_FINAL_CTL_OUTPUT_FILE			${DESIGN_NAME}.mapped.ctl
set DCRM_DFT_FINAL_PROTOCOL_OUTPUT_FILE			${DESIGN_NAME}.mapped.scan.spf
set DCRM_DFT_FINAL_SCAN_COMPR_PROTOCOL_OUTPUT_FILE	${DESIGN_NAME}.mapped.scancompress.spf


#################################################################################
# Formality Flow Files
#################################################################################

set DCRM_SVF_OUTPUT_FILE 				${DESIGN_NAME}.mapped.svf

set FMRM_UNMATCHED_POINTS_REPORT			${DESIGN_NAME}.fmv_unmatched_points.rpt

set FMRM_FAILING_SESSION_NAME				${DESIGN_NAME}
set FMRM_FAILING_POINTS_REPORT				${DESIGN_NAME}.fmv_failing_points.rpt
set FMRM_ABORTED_POINTS_REPORT				${DESIGN_NAME}.fmv_aborted_points.rpt
set FMRM_ANALYZE_POINTS_REPORT				${DESIGN_NAME}.fmv_analyze_points.rpt

#################################################################################
# Design Compiler Top-Down Reference Methodology Setup
# Script: dc_setup.tcl
# Version: D-2010.03 (March 29, 2010)
# Copyright (C) 2007-2010 Synopsys, Inc. All rights reserved.
#################################################################################

#################################################################################
#Ted's changes
#-Set max cores to 4
#-Added list of src files, does NOT include parameters.v (place the desired parameters.v in the current directory)
#-
#################################################################################


#################################################################################
# Setup Variables
#
# Modify settings in this section to customize your DC-RM run.
#################################################################################

# Portions of dc_setup.tcl may be used by other tools so do check for DC only commands
if {$synopsys_program_name == "dc_shell"}  {

  # Use the set_host_options command to enable multicore optimization to improve runtime.
  # Note that this feature has special usage and license requirements.  Please refer
  # to the "Support for Multicore Technology" section in the Design Compiler User Guide
  # for multicore usage guidelines.
  # Note: This is a DC Ultra feature and is not supported in DC Expert.

  set_host_options -max_cores 4

  # Change alib_library_analysis_path to point to a central cache of analyzed libraries
  # to save some runtime and disk space.  The following setting only reflects the
  # the default value and should be changed to a central location for best results.

  set_app_var alib_library_analysis_path .

  # Add any additional DC variables needed here
}

# current directory for running synthesis
#/home/faculty-staff/mario.casu/work/macloc/pe/syn
# source directory
#/home/faculty-staff/mario.casu/work/macloc/git_repo/macloc/PE_v4

# CAMBIARE
# These are the vhdl files to be included in the design

set cata_files $RTL_DIR/$MODULE_TYPE/stuff/$kind

set RTL_SOURCE_FILES  [list\
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/ccs_in_v1.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/mgc_io_sync_v2.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/mgc_shift_comps_v5.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/mgc_shift_bl_beh_v5.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/mgc_shift_l_beh_v5.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/ccs_in_wait_v1.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/ccs_in_rdy_v1.vhd \
  /eda/mentor/2020-21/RHELx86/CATAPULT_10.5c/Mgc_home/pkgs/siflibs/mgc_inout_stdreg_en_v2.vhd \
 /home/phd-students/luca.urbinati/Reconfigurable-Multiplier/catapult_libraries/src_reconfigurable_multipliers/multiplier_${MUL_NAME}_noioreg.vhd \
  $path_/$rtl_ ]
#
#  $RTL_DIR/$MODULE_TYPE/rtl_$MODULE_TYPE.vhdl]


# The following variables are used by scripts in dc_scripts to direct the location
# of the output files

set REPORTS_DIR "reports"
set RESULTS_DIR "results"

file mkdir ${REPORTS_DIR}
file mkdir ${RESULTS_DIR}

#################################################################################
# Library Setup
#
# This section is designed to work with the settings from common_setup.tcl
# without any additional modification.
#################################################################################

# Define all the library variables shared by all the front-end tools

set_app_var search_path ". ${ADDITIONAL_SEARCH_PATH} $search_path"


# Milkyway variable settings

# Make sure to define the following Milkyway library variables
# mw_logic1_net, mw_logic0_net and mw_design_library are needed by write_milkyway


set_app_var mw_logic1_net ${MW_POWER_NET}
set_app_var mw_logic0_net ${MW_GROUND_NET}

set mw_reference_library ${MW_REFERENCE_LIB_DIRS}
set mw_design_library ${DCRM_MW_LIBRARY_NAME}

set mw_site_name_mapping [list CORE unit Core unit core unit]

# The remainder of the setup below should only be performed in Design Compiler
if {$synopsys_program_name == "dc_shell"}  {

  # Include all libraries for multi-Vth leakage power optimization

  set_app_var target_library ${TARGET_LIBRARY_FILES}
  set_app_var synthetic_library dw_foundation.sldb
  set_app_var link_library "* $target_library $ADDITIONAL_LINK_LIB_FILES $synthetic_library"

  # Set min libraries if they exist
  foreach {max_library min_library} $MIN_LIBRARY_FILES {
	
    set_min_library $max_library -min_version $min_library
	puts "ciao max"
	puts $max_library
	puts "ciao min"
	puts $min_library
  }
	puts "ciaone co"

  if {[shell_is_in_topographical_mode]} {

    # Only create new Milkyway design library if it doesn't already exist
    if {![file isdirectory $mw_design_library ]} {
      create_mw_lib   -technology $TECH_FILE \
                      -mw_reference_library $mw_reference_library \
                      $mw_design_library
    } else {
      # If Milkyway design library already exists, ensure that it is consistent with specified Milkyway reference libraries
      set_mw_lib_reference $mw_design_library -mw_reference_library $mw_reference_library
    }

    open_mw_lib     $mw_design_library

    check_library

    set_tlu_plus_files -max_tluplus $TLUPLUS_MAX_FILE \
                       -min_tluplus $TLUPLUS_MIN_FILE \
                       -tech2itf_map $MAP_FILE

    check_tlu_plus_files

  }

  #################################################################################
  # Library Modifications
  #
  # Apply library modifications here after the libraries are loaded.
  #################################################################################

  if {[file exists [which ${LIBRARY_DONT_USE_FILE}]]} {
    source -echo -verbose ${LIBRARY_DONT_USE_FILE}
  }
} 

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
# Setup some variable to set the clock frequency
# These can be put in the common_options.tcl file 
#  if you want them chip-wide
#set PE_CLK_FREQ 2000.0
set M_CLK_TRAN 0.1
set M_CLK_PER [expr 1000.0 / $FREQ]
set M_CLK_SETUP_MARGIN [expr 0.1 * $M_CLK_PER]
set M_CLK_HOLD_MARGIN [expr 0.1 * $M_CLK_PER]

set MAX_IN_DELAY  [expr 0.1 * $M_CLK_PER]
set MAX_IO_DELAY  [expr 0.8 * $M_CLK_PER]
set MAX_OUT_DELAY [expr 0.1 * $M_CLK_PER]

# This is the basic command for creating a clock
# This creates a clock with a period $PE_CLK_PER on pin ck

#xtest_sdc back_anno
create_clock -p $M_CLK_PER clk 

# Clock transition time, in our library this is the 20-80 time
# If you want you can describe different rise/fall times
set_clock_transition $M_CLK_TRAN [get_clock clk]

#sets a clock margin
set_clock_uncertainty -setup $M_CLK_SETUP_MARGIN [get_clock clk]
set_clock_uncertainty -hold $M_CLK_HOLD_MARGIN [get_clock clk]

# CAMBIARE

puts "look_here"
puts $TLIB
#if {$TLIB == "ll"} {
  # set the driver to be a Size 8 inverter
  #set_driving_cell -lib_cell C12T28SOI_LL_IVX8_P0 [all_inputs]


#xtest_sdc back_anno
#set_driving_cell -lib_cell C12T28SOI_LL_BFX4_P0 [all_inputs]
  # set load of the outputs
  #set_load [load_of [get_lib_pins C28SOI_SC_12_CORE_LL/C12T28SOI_LL_IVX8_P0/A]] [all_outputs]

#xtest_sdc back_anno
#set_load [load_of [get_lib_pins C28SOI_SC_12_CORE_LL/C12T28SOI_LL_BFX4_P0/A]] [all_outputs]
	
puts [get_lib_pins C28SOI_SC_12_CORE_LL/C12T28SOI_LL_BFX4_P0/A]
puts [load_of [get_lib_pins C28SOI_SC_12_CORE_LL/C12T28SOI_LL_BFX4_P0/A]]
	

#} else {
  #set_driving_cell -lib_cell C12T28SOI_LR_IVX8_P0 [all_inputs]
  #set_load [load_of [get_lib_pins C28SOI_SC_12_CORE_LR/C12T28SOI_LR_IVX8_P0/A]] [all_outputs]

puts "wrong choice"
#}

# Set the IO Constraints
#set_input_delay 0.3 [remove_from_collection [all_inputs]  [all_clocks] ]

#set_input_delay 0.1 -clock clk  [remove_from_collection [all_inputs] [get_port clk] ]
#set_output_delay 0.1 -clock clk  [all_outputs]
#xtest_sdc back_anno
#set_input_delay $MAX_IN_DELAY -clock clk  [remove_from_collection [all_inputs] [get_port clk] ]
#xtest_sdc back_anno
#set_output_delay $MAX_OUT_DELAY -clock clk  [all_outputs]

#setup combination path delays
#set_max_delay 1.0 -from [all_inputs] -to [all_outputs]
#set_max_delay 0.5 -from [all_inputs] -to [all_outputs]
#xtest_sdc back_anno
#set_max_delay $MAX_IO_DELAY -from [all_inputs] -to [all_outputs]

# CAMBIARE
# Set false paths
# A false path is a timing path that cannot propagate a signal. 
# The set_false_path command defines paths as false to disable delay checking on them
# and to increase runtime.
#set_false_path -from CTRLR*
set_false_path -from rst
#xtest_sdc back_anno
#set_false_path -from OUT_rsc_*_q* -to OUT_rsc_*_d*
#xtest_sdc back_anno
#set_false_path -from OUTBUFF_rsc_*_q* -to OUT_rsc_*_d*
#xtest_sdc back_anno
#set_false_path -from OUTBUFF_rsc_*_q* -to OUTBUFF_rsc_*_d*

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
set data_inputs [list {INPUT_HH_rsc_q[*]} {INPUT*} {IN_*} {NEW*} {WEIGHT*} {K*} {PAD*} {OUT*} {OUTBUFF*} RST_OUT_ACC_rsc_dat EN_QUANTIZATION_rsc_dat {CONFIG1_rsc_dat[*]} {CONFIG2_rsc_dat[*]} EN_RELU_rsc_dat {OUT_CH_rsc_dat[*]} {WEIGHTS_CROSSPRODUCT_rsc_dat[*]} {SCALING_FACTOR_INPUTS_WEIGHTS_rsc_dat[*]} {BIASQ_SCALED_rsc_dat[*]} {SCALING_FACTOR_OUT_INVERSE_rsc_dat[*]} {Z_O2_rsc_dat[*]}]


if {$SAIF == "1"} {

        read_saif -auto_map_names -input $path_/$saif_ -instance_name scverify_top/rtl -verbose
        
}


if {$RETIMING == "1"} {
  set_optimize_registers
}


if {$sdc_en == "1"} {
  read_sdc $path_/$sdc_

}

if {$SAIF == "0"} {

   set_switching_activity -static_probability 0.0 -toggle_rate 0.0 -base_clock clk rst
   set_switching_activity -static_probability 0.5 -toggle_rate $esw_inn -base_clock clk $data_inputs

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
optimize_registers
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
write -f verilog -hierarchy -output ${RESULTS_DIR}/${RESULTS}/gate.dc.vhdl.v

write_sdc -nosplit ${RESULTS_DIR}/${RESULTS}/gate.dc.vhdl.sdc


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


file delete -force alib-52
file delete -force MGC_HLS_autoread
file delete -force WORK_autoread

exec touch DC_ext_report.check


exit
