# Setup some variable to set the clock frequency
# These can be put in the common_options.tcl file 
#  if you want them chip-wide
#set PE_CLK_FREQ 2000.0
set M_CLK_TRAN 0.1
set M_CLK_PER [expr 1000.0 / $FREQ]
set M_CLK_SETUP_MARGIN [expr 0.1 * $M_CLK_PER]
set M_CLK_HOLD_MARGIN [expr 0.1 * $M_CLK_PER]


# This is the basic command for creating a clock
# This creates a clock with a period $PE_CLK_PER on pin ck
create_clock -p $M_CLK_PER clk 

# Clock transition time, in our library this is the 20-80 time
# If you want you can describe different rise/fall times
set_clock_transition $M_CLK_TRAN [get_clock clk]

#sets a clock margin
set_clock_uncertainty -setup $M_CLK_SETUP_MARGIN [get_clock clk]
set_clock_uncertainty -hold $M_CLK_HOLD_MARGIN [get_clock clk]

# CAMBIARE
if {$TLIB == "ll"} {
  # set the driver to be a Size 8 inverter
  #set_driving_cell -lib_cell C12T28SOI_LL_IVX8_P0 [all_inputs]
  set_driving_cell -lib_cell C12T28SOI_LL_BFX4_P0 [all_inputs]
  # set load of the outputs
  #set_load [load_of [get_lib_pins C28SOI_SC_12_CORE_LL/C12T28SOI_LL_IVX8_P0/A]] [all_outputs]
  set_load [load_of [get_lib_pins C28SOI_SC_12_CORE_LL/C12T28SOI_LL_BFX4_P0/A]] [all_outputs]
} else {
  set_driving_cell -lib_cell C12T28SOI_LR_IVX8_P0 [all_inputs]
  set_load [load_of [get_lib_pins C28SOI_SC_12_CORE_LR/C12T28SOI_LR_IVX8_P0/A]] [all_outputs]
}

# Set the IO Constraints
#set_input_delay 0.3 [remove_from_collection [all_inputs]  [all_clocks] ]

set_input_delay 0.1 -clock clk  [remove_from_collection [all_inputs] [get_port clk] ]
set_output_delay 0.1 -clock clk  [all_outputs]

#setup combination path delays
#set_max_delay 1.0 -from [all_inputs] -to [all_outputs]
set_max_delay 0.5 -from [all_inputs] -to [all_outputs]

# CAMBIARE
# Set false paths
#set_false_path -from CTRLR*
set_false_path -from rst
