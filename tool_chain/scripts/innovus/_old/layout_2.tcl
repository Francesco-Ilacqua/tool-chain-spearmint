#area post-sintesis x1.3, area post-layout x1.9 -> sqrt and obtain side size
#estimated area shuold be scaled with a factor to modulate in case of recompiltion, to converge to 50%+-5%
#must have a area utilization of 50-55%, in case of area utilization above should increase area.
#init variables

getDrawView
loadWorkspace -name Physical

set OUTPUT_FOLDER "output"
set DESIGN_TYPE "conv"
set DESIGN_VERSION "max"
set DESIGN_DNA "synth_1000MHz"

#set INPUT_FOLDER "./input"
#set DESIGN_FOLDER "test_DC"
#set INPUT_DESIGN_TYPE "conv2d_m4_v10_reconf.mapped"

set DENSITY "0.3"

getDrawView
loadWorkspace -name Physical

#loading default settings
source scripts/Default_WSdc.globals

#copia dello script a fini replicativi
file mkdir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves
file copy -force ./scripts/layout_2.tcl ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/layout.tcl
file copy -force ./scripts/layout_2.tcl ${OUTPUT_FOLDER}/${DESIGN_TYPE}_${DESIGN_VERSION}_${DESIGN_DNA}.tcl

setMultiCpuUsage -localCpu 24
init_design

getIoFlowFlag
setIoFlowFlag 0
getFPlanMode -help
#fP: aspect_ratio density spacing
floorPlan -r 1.0 $DENSITY 20 20 20 20	
uiSetTool select
getIoFlowFlag
fit

set sprCreateIeRingOffset 1.0
set sprCreateIeRingThreshold 1.0
set sprCreateIeRingJogDistance 1.0
set sprCreateIeRingLayers {}
set sprCreateIeRingOffset 1.0
set sprCreateIeRingThreshold 1.0
set sprCreateIeRingJogDistance 1.0
set sprCreateIeRingLayers {}
set sprCreateIeStripeWidth 10.0
set sprCreateIeStripeThreshold 1.0
set sprCreateIeStripeWidth 10.0
set sprCreateIeStripeThreshold 1.0
set sprCreateIeRingOffset 1.0
set sprCreateIeRingThreshold 1.0
set sprCreateIeRingJogDistance 1.0
set sprCreateIeRingLayers {}
set sprCreateIeStripeWidth 10.0
set sprCreateIeStripeThreshold 1.0

#######################
#ring power supply net#
#######################
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer metal10 -stacked_via_bottom_layer metal1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets { VDD VSS } -type core_rings -around user_defined -center 0 -spacing 0.5 -width 2 -offset 1.8 -threshold auto -layer {bottom IA top IA right IB left IB}
setAddStripeMode -ignore_block_check false -break_at none -route_over_rows_only false -rows_without_stripes_only false -extend_to_closest_target none -stop_at_last_wire_for_area false -partial_set_thru_domain false -ignore_nondefault_domains false -trim_antenna_back_to_shape none -spacing_type edge_to_edge -spacing_from_block 0 -stripe_min_length stripe_width -stacked_via_top_layer LB -stacked_via_bottom_layer M1 -via_using_exact_crossover_size false -split_vias false -orthogonal_only true -allow_jog { padcore_ring  block_ring } -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape  }
addStripe -nets {VSS VDD} -layer M4 -direction vertical -width 2 -spacing 0.5 -start_from left -switch_layer_over_obs false -max_same_layer_jog_length 2 -padcore_ring_top_layer_limit LB -padcore_ring_bottom_layer_limit M1 -block_ring_top_layer_limit LB -block_ring_bottom_layer_limit M1 -use_wire_group 0 -set_to_set_distance 10 -snap_wire_center_to_grid None
clearGlobalNets
globalNetConnect VDD -type pgpin -pin VDD -all
setAnalysisMode -analysisType onChipVariation -skew true
globalNetConnect VDD -type pgpin -pin VDD -all
globalNetConnect VSS -type pgpin -pin VSS -all
globalNetConnect VDD -type pgpin -pin VDDs -all
globalNetConnect VSS -type pgpin -pin VSSs -all
globalNetConnect VDD -net VDD -all
globalNetConnect VSS -net VSS -all

setSrouteMode -viaConnectToShape { noshape }
sroute -connect { blockPin padPin padRing corePin floatingStripe } -layerChangeRange { M1(1) LB(11) } -blockPinTarget { nearestTarget } -padPinPortConnect { allPort oneGeom } -padPinTarget { nearestTarget } -corePinTarget { firstAfterRowEnd } -floatingStripeTarget { blockring padring ring stripe ringpin blockpin followpin } -allowJogging 1 -crossoverViaLayerRange { M1(1) LB(11) } -nets { VDD VSS } -allowLayerChange 1 -blockPin useLef -targetViaLayerRange { M1(1) LB(11) } -corePinLayer { M1(1) LB(11) }
setPlaceMode -reset
setPlaceMode -congEffort auto -timingDriven 1 -clkGateAware 1 -powerDriven 0 -ignoreScan 1 -reorderScan 1 -ignoreSpare 0 -placeIOPins 1 -moduleAwareSpare 0 -preserveRouting 1 -rmAffectedRouting 0 -checkRoute 0 -swapEEQ 0
setPlaceMode -fp false

##############
#place design#
##############
place_design

setDrawView place

timeDesign -preCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postplace_prects

gpsPrivate::masterAndSlaveCPU

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_gps.enc

#optDesign -preCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postopt_prects

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_optD.enc

#####
#cts#
#####

#attention to clock name
create_ccopt_clock_tree -name clk -source clk		

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_clock_tree.enc

#ccopt_design

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_ccopt_design.enc

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postcts_preopt

#optDesign -postCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postcts_preopt

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_reports.enc

#######
#route#
#######
routeDesign

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postRoute -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postroute

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_route.enc

optDesign -postRoute -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postRouteOptTiming

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postRoute -outdir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/final
#adjusted .v file
saveNetlist ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/${DESIGN_VERSION}_${DESIGN_DNA}.v	
write_sdc ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/${DESIGN_VERSION}_${DESIGN_DNA}.sdc
#parassitic extraction
reset_parasitics

extractRC
#delay estimation
rcOut -spef ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/${DESIGN_VERSION}_${DESIGN_DNA}.spef	

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/almost_final.enc

write_sdf ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/${DESIGN_VERSION}_${DESIGN_DNA}.sdf -abstracted_model -recompute_delay_calc 
#last save#
saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/final.enc
write_sdc 
#
#
puts "finiu u film cumpa"
#end script
