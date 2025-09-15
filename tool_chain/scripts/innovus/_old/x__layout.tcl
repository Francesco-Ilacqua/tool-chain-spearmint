#area post-sintesis x1.3, area post-layout x1.9 -> sqrt and obtain side size
#estimated area shuold be scaled with a factor to modulate in case of recompiltion, to converge to 50%+-5%
#must have a area utilization of 50-55%, in case of area utilization above should increase area.
#init variables

getDrawView
loadWorkspace -name Physical

set OUTPUT_FOLDER "output"
set DESIGN_TYPE "conv"
set DESIGN_VERSION "300MHz_200MHz"
set DESIGN_DNA "boh"

set INPUT_FOLDER "./input"
set DESIGN_FOLDER "300MHz_200MHz"
set INPUT_DESIGN_TYPE "gate.dc.vhdl"

set DENSITY "0.3"

set init_design_netlisttype verilog

getDrawView
loadWorkspace -name Physical

#loading default settings
source scripts/Default.globals

set init_design_netlisttype verilog
set init_verilog $INPUT_FOLDER/$DESIGN_FOLDER/$INPUT_DESIGN_TYPE.v

set init_pwr_net "vdd vdds"
set init_gnd_net "gnd gnds"

#create_constraint_mode -name CONSTRAINTS -sdc_files [subst { ${INPUT_FOLDER}/${DESIGN_FOLDER}/${INPUT_DESIGN_TYPE}.sdc }]

set init_lef_file {/home/phd-students/filippo.minnella/workspace/short_paths_algo/lef/technology.8T.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CORE_LL@2.2@20131004.0/LEF/C28SOI_SC_12_CORE_LL.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CLK_LL@2.2@20131004.0/LEF/C28SOI_SC_12_CLK_LL.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/clock_tree.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/floorplan_vias.3.8T.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/viarule_generate.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB@1.1@20120824.0/SIP/physical/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/SiteDefKit_cmos28@1.4@20120720.0/LEF/sites.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/SiteDefKit_cmos28@1.4@20120720.0/LEF/lib_property.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB@1.1@20120824.0/CADENCE/LEF/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB_soc.lef}
# /
#software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/technology.12T.lef }

set init_mmmc_file ./scripts/mmmc_single.tcl	
#defines the mode of timing anamysis


#copia dello script a fini replicativi
file mkdir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves
file copy -force ./scripts/layout.tcl ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/layout.tcl
file copy -force ./scripts/layout.tcl ${OUTPUT_FOLDER}/${DESIGN_TYPE}_${DESIGN_VERSION}_${DESIGN_DNA}.tcl

setMultiCpuUsage -localCpu 24
#setDesignMode -process 28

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
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer LB -stacked_via_bottom_layer M1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets {vdd gnd} -type core_rings -follow core -layer {top M1 bottom M1 left M2 right M2} -width {top 4.5 bottom 4.5 left 4.5 right 4.5} -spacing {top 0.5 bottom 0.5 left 0.5 right 0.5} -offset {top 1.8 bottom 1.8 left 1.8 right 1.8} -center 1 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer LB -stacked_via_bottom_layer M1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets {vdd gnd} -type core_rings -follow core -layer {top M1 bottom M1 left M2 right M2} -width {top 4.5 bottom 4.5 left 4.5 right 4.5} -spacing {top 0.5 bottom 0.5 left 0.5 right 0.5} -offset {top 1.8 bottom 1.8 left 1.8 right 1.8} -center 1 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None
addStripe -nets {gnd vdd} -layer M4 -direction vertical -width 2 -spacing 0.5 -start_from left -switch_layer_over_obs false -max_same_layer_jog_length 2 -padcore_ring_top_layer_limit LB -padcore_ring_bottom_layer_limit M1 -block_ring_top_layer_limit LB -block_ring_bottom_layer_limit M1 -use_wire_group 0 -set_to_set_distance 10 -snap_wire_center_to_grid None
clearGlobalNets
globalNetConnect vdd -type pgpin -pin vdd -all
setAnalysisMode -analysisType onChipVariation -skew true
globalNetConnect vdd -type pgpin -pin vdd -all
globalNetConnect gnd -type pgpin -pin gnd -all
globalNetConnect vdd -type pgpin -pin vdds -all
globalNetConnect gnd -type pgpin -pin gnds -all
globalNetConnect vdd -net vdd -all
globalNetConnect gnd -net gnd -all

#setSrouteMode -viaConnectToShape { noshape }
#sroute -connect { blockPin padPin padRing corePin floatingStripe } -layerChangeRange { M1(1) LB(11) } -blockPinTarget { nearestTarget } -padPinPortConnect { allPort oneGeom } -padPinTarget { nearestTarget } -corePinTarget { firstAfterRowEnd } -floatingStripeTarget { blockring padring ring stripe ringpin blockpin followpin } -allowJogging 1 -crossoverViaLayerRange { M1(1) LB(11) } -nets { vdd gnd } -allowLayerChange 1 -blockPin useLef -targetViaLayerRange { M1(1) LB(11) } -corePinLayer { M1(1) LB(11) }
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

###added sroute
gpsPrivate::masterAndSlaveCPU
setSrouteMode -viaConnectToShape { noshape }
sroute -connect { blockPin padPin padRing corePin floatingStripe } -layerChangeRange { M1(1) LB(11) } -blockPinTarget { nearestTarget } -padPinPortConnect { allPort oneGeom } -padPinTarget { nearestTarget } -corePinTarget { firstAfterRowEnd } -floatingStripeTarget { blockring padring ring stripe ringpin blockpin followpin } -allowJogging 1 -crossoverViaLayerRange { M1(1) LB(11) } -nets { vdd gnd } -allowLayerChange 1 -blockPin useLef -targetViaLayerRange { M1(1) LB(11) }

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

optDesign -preCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postopt_prects

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_optD.enc

#####
#cts#
#####

#attention to clock name

set ccopt property target max trans 0.05
set ccopt property target skew 0.5

create_ccopt_clock_tree -name clk -source clk		

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_clock_tree.enc

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

ccopt_design

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/design_post_ccopt_design.enc

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postcts_preopt

optDesign -postCTS -outDir ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/postcts_preopt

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

#parassitic extraction
reset_parasitics

extractRC
#delay estimation
rcOut -spef ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/${DESIGN_VERSION}_${DESIGN_DNA}.spef	

saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/almost_final.enc

write_sdf ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/${DESIGN_VERSION}_${DESIGN_DNA}.sdf -abstracted_model -recompute_delay_calc 
#last save#
saveDesign ${OUTPUT_FOLDER}/${DESIGN_TYPE}/${DESIGN_VERSION}_${DESIGN_DNA}/saves/final.enc
#
#
puts "finiu u film cumpa"
#end script
