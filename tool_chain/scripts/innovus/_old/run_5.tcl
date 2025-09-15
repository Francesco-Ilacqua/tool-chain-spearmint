set OUTPUT_FOLDER "output"
set DESIGN_TYPE "conv"
set DESIGN_VERSION "1GHz_500MHz"
set DESIGN_DNA "boh_gg_fast"

set INPUT_FOLDER "./input"
#set DESIGN_FOLDER "300MHz_200MHz"
set DESIGN_FOLDER $DESIGN_VERSION

set INPUT_DESIGN_TYPE "gate.dc.vhdl"

set DENSITY "0.3"

source ./scripts/layout_novar_2.tcl
