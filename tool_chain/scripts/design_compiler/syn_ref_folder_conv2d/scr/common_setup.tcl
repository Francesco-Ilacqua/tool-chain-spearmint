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
set DESIGN_NAME                    "syn_ref"  ;#  The name of the top-level design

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
                                     /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CLK_LL@2.2@20131004.0/libs" ;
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

