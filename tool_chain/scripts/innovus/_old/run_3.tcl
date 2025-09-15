set OUTPUT_FOLDER "output"
set DESIGN_TYPE "conv"
set DESIGN_VERSION "500MHz_300MHz"
set DESIGN_DNA "boh"

set INPUT_FOLDER "./input"
#set DESIGN_FOLDER "300MHz_200MHz"
set DESIGN_FOLDER $DESIGN_VERSION

set INPUT_DESIGN_TYPE "gate.dc.vhdl"

set DENSITY "0.3"

source ./scripts/layout_novar.tcl
