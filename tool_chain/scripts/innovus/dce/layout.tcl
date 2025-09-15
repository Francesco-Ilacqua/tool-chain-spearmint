
#getDrawView
#loadWorkspace -name Physical

set OUTPUT_FOLDER "output"

set INPUT_FOLDER "./input"

set DENSITY "0.3"

set op_freq [ expr { $FREQ * $F_scale } ]

set init_design_netlisttype verilog

#getDrawView
#loadWorkspace -name Physical

#loading default settings
#source scripts/Default.globals

set init_design_netlisttype verilog
set init_verilog $INPUT_FOLDER/netlist.v

set init_pwr_net "vdd vdds"
set init_gnd_net "gnd gnds"

#create_constraint_mode -name CONSTRAINTS -sdc_files [subst { ${INPUT_FOLDER}/${DESIGN_FOLDER}/${INPUT_DESIGN_TYPE}.sdc }]

#set init_lef_file {/home/phd-students/filippo.minnella/workspace/short_paths_algo/lef/technology.8T.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CORE_LL@2.2@20131004.0/LEF/C28SOI_SC_12_CORE_LL.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_SC_12_CLK_LL@2.2@20131004.0/LEF/C28SOI_SC_12_CLK_LL.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/clock_tree.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/floorplan_vias.3.8T.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/viarule_generate.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB@1.1@20120824.0/SIP/physical/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/SiteDefKit_cmos28@1.4@20120720.0/LEF/sites.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/SiteDefKit_cmos28@1.4@20120720.0/LEF/lib_property.lef /software/design-kits/cmp/28nm_fdsoi/v2p5/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB@1.1@20120824.0/CADENCE/LEF/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB_soc.lef}

#set init_lef_file {/home/phd-students/filippo.minnella/workspace/short_paths_algo/lef/technology.8T.lef /home/thesis/francesco.ilacqua/lef/C28SOI_SC_12_CORE_LL.lef /home/thesis/francesco.ilacqua/lef/C28SOI_SC_12_CLK_LL@2.2@20131004.0/LEF/C28SOI_SC_12_CLK_LL.lef /home/thesis/francesco.ilacqua/lef/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/clock_tree.lef /home/thesis/francesco.ilacqua/lef/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/floorplan_vias.3.8T.lef /home/thesis/francesco.ilacqua/lef/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/viarule_generate.lef /home/thesis/francesco.ilacqua/lef/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB@1.1@20120824.0/SIP/physical/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB.lef /home/thesis/francesco.ilacqua/lef/SiteDefKit_cmos28@1.4@20120720.0/LEF/sites.lef /home/thesis/francesco.ilacqua/lef/SiteDefKit_cmos28@1.4@20120720.0/LEF/lib_property.lef /home/thesis/francesco.ilacqua/lef/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB@1.1@20120824.0/CADENCE/LEF/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB_soc.lef }


set init_lef_file {/home/phd-students/filippo.minnella/workspace/short_paths_algo/lef/technology.8T.lef \ 
    /home/thesis/francesco.ilacqua/lef/C28SOI_SC_12_CORE_LL.lef \
    /home/thesis/francesco.ilacqua/lef/C28SOI_SC_12_CLK_LL.lef \ 
    /home/thesis/francesco.ilacqua/lef/clock_tree.lef \ 
    /home/thesis/francesco.ilacqua/lef/floorplan_vias.3.8T.lef \ 
    /home/thesis/francesco.ilacqua/lef/viarule_generate.lef \ 
    /home/thesis/francesco.ilacqua/lef/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB.lef \ 
    /home/thesis/francesco.ilacqua/lef/sites.lef \ 
    /home/thesis/francesco.ilacqua/lef/lib_property.lef \ 
    /home/thesis/francesco.ilacqua/lef/C28SOI_IO_SF_BASIC_EG_6U1X2U2X2T8XLB_soc.lef }
    
# /
#software/design-kits/cmp/28nm_fdsoi/v2p5/CadenceTechnoKit_cmos028FDSOI_6U1x_2U2x_2T8x_LB_LowPower@1.0.1@20121114.0/LEF/technology.12T.lef }

set init_mmmc_file ./mmmc_single.tcl	
#defines the mode of timing anamysis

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

timeDesign -preCTS -outDir ${OUTPUT_FOLDER}/postplace_prects

gpsPrivate::masterAndSlaveCPU

saveDesign ${OUTPUT_FOLDER}/saves/design_post_gps.enc

###added sroute
gpsPrivate::masterAndSlaveCPU
setSrouteMode -viaConnectToShape { noshape }
sroute -connect { blockPin padPin padRing corePin floatingStripe } -layerChangeRange { M1(1) LB(11) } -blockPinTarget { nearestTarget } -padPinPortConnect { allPort oneGeom } -padPinTarget { nearestTarget } -corePinTarget { firstAfterRowEnd } -floatingStripeTarget { blockring padring ring stripe ringpin blockpin followpin } -allowJogging 1 -crossoverViaLayerRange { M1(1) LB(11) } -nets { vdd gnd } -allowLayerChange 1 -blockPin useLef -targetViaLayerRange { M1(1) LB(11) }

#for faster pnr
optDesign -preCTS -outDir ${OUTPUT_FOLDER}/postopt_prects

saveDesign ${OUTPUT_FOLDER}/saves/design_post_optD.enc

#####
#cts#
#####

#attention to clock name
create_ccopt_clock_tree -name clk -source clk		

saveDesign ${OUTPUT_FOLDER}/saves/design_post_clock_tree.enc

ccopt_design

saveDesign ${OUTPUT_FOLDER}/saves/design_post_ccopt_design.enc

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postCTS -outDir ${OUTPUT_FOLDER}/postcts_preopt

optDesign -postCTS -outDir ${OUTPUT_FOLDER}/postcts_preopt

saveDesign ${OUTPUT_FOLDER}/saves/design_post_reports.enc

#######
#route#
#######
routeDesign

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postRoute -outDir ${OUTPUT_FOLDER}/postroute

saveDesign ${OUTPUT_FOLDER}/saves/design_post_route.enc

optDesign -postRoute -outDir ${OUTPUT_FOLDER}/postRouteOptTiming

setAnalysisMode -analysisType onChipVariation -skew true -clockpropagation sdcControl

timeDesign -postRoute -outdir ${OUTPUT_FOLDER}/final
#adjusted .v file
saveNetlist ${OUTPUT_FOLDER}/design.v	

#parassitic extraction
reset_parasitics

extractRC
#delay estimation
rcOut -spef ${OUTPUT_FOLDER}/design.spef	

saveDesign ${OUTPUT_FOLDER}/saves/almost_final.enc

write_sdf ${OUTPUT_FOLDER}/design.sdf -abstracted_model -recompute_delay_calc 
#last save#
saveDesign ${OUTPUT_FOLDER}/saves/final.enc
#
#
puts "finiu u film cumpa"
#end script

set_power_output_dir -reset
set_power_output_dir ./output/report
set_default_switching_activity -reset
set_default_switching_activity -input_activity $esw_inn -period $op_freq
read_activity_file -reset
set_power -reset
set_powerup_analysis -reset
set_dynamic_power_simulation -reset
report_power -rail_analysis_format VS -outfile power_report.rpt

report_area > output/report/report_area.rpt
reportGateCount > output/report/report_gate.rpt

exec touch innovus_report.check

exit
