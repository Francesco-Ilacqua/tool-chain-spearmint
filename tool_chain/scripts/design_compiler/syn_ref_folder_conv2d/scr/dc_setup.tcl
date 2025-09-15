source -echo -verbose ./scr/common_setup.tcl
source -echo -verbose ./scr/dc_setup_filenames.tcl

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
#  $RTL_DIR/$MODULE_TYPE/rtl_$MODULE_TYPE.vhdl]
  $cata_files/rtl.vhdl]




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
