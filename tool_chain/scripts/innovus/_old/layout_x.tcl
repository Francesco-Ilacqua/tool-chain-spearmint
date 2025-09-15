
#IMPSP-2021

init_design

getIoFlowFlag
setIoFlowFlag 0
floorPlan -site ENC_CORE_1 -r 1 0.3 20 20 20 20
uiSetTool select
getIoFlowFlag
fit
setIoFlowFlag 0
floorPlan -site ENC_CORE_1 -r 0.996643838723 0.299932 10.032 10 10 10
uiSetTool select
getIoFlowFlag
fit
setIoFlowFlag 0
floorPlan -site ENC_CORE_1 -r 0.996643838723 0.299932 10.064 10.0 10.064 10.0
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

setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer metal10 -stacked_via_bottom_layer metal1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets {VDD VSS} -type core_rings -follow core -layer {top metal1 bottom metal1 left metal2 right metal2} -width {top 0.8 bottom 0.8 left 0.8 right 0.8} -spacing {top 0.8 bottom 0.8 left 0.8 right 0.8} -offset {top 1.8 bottom 1.8 left 1.8 right 1.8} -center 1 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer metal10 -stacked_via_bottom_layer metal1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets {VDD VSS} -type core_rings -follow core -layer {top metal1 bottom metal1 left metal2 right metal2} -width {top 0.8 bottom 0.8 left 0.8 right 0.8} -spacing {top 0.8 bottom 0.8 left 0.8 right 0.8} -offset {top 1.8 bottom 1.8 left 1.8 right 1.8} -center 1 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer LB -stacked_via_bottom_layer M1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets {VDD VSS} -type core_rings -follow core -layer {top M1 bottom M1 left M2 right M2} -width {top 1.8 bottom 1.8 left 1.8 right 1.8} -spacing {top 1.8 bottom 1.8 left 1.8 right 1.8} -offset {top 1.8 bottom 1.8 left 1.8 right 1.8} -center 1 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 -skip_crossing_trunks none -stacked_via_top_layer LB -stacked_via_bottom_layer M1 -via_using_exact_crossover_size 1 -orthogonal_only true -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape }
addRing -nets {VDD VSS} -type core_rings -follow core -layer {top M1 bottom M1 left M2 right M2} -width {top 1.8 bottom 1.8 left 1.8 right 1.8} -spacing {top 1.8 bottom 1.8 left 1.8 right 1.8} -offset {top 1.8 bottom 1.8 left 1.8 right 1.8} -center 1 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None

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
setAddStripeMode -ignore_block_check false -break_at none -route_over_rows_only false -rows_without_stripes_only false -extend_to_closest_target none -stop_at_last_wire_for_area false -partial_set_thru_domain false -ignore_nondefault_domains false -trim_antenna_back_to_shape none -spacing_type edge_to_edge -spacing_from_block 0 -stripe_min_length stripe_width -stacked_via_top_layer LB -stacked_via_bottom_layer M1 -via_using_exact_crossover_size false -split_vias false -orthogonal_only true -allow_jog { padcore_ring  block_ring } -skip_via_on_pin {  standardcell } -skip_via_on_wire_shape {  noshape   }
addStripe -nets {VDD VSS} -layer M1 -direction vertical -width 1.8 -spacing 1.8 -set_to_set_distance 100 -start_from left -switch_layer_over_obs false -max_same_layer_jog_length 2 -padcore_ring_top_layer_limit LB -padcore_ring_bottom_layer_limit M1 -block_ring_top_layer_limit LB -block_ring_bottom_layer_limit M1 -use_wire_group 0 -snap_wire_center_to_grid None

clearGlobalNets

globalNetConnect VDD -type pgpin -pin VDD -all
globalNetConnect GND -type pgpin -pin VSS -all
globalNetConnect VDD -type pgpin -pin VDDs -all
globalNetConnect GND -type pgpin -pin VSSs -all
globalNetConnect VDD -net VDD -all
globalNetConnect GND -net VSS -all

setMultiCpuUsage -localCpu 24
setDesignMode -process 28

setSrouteMode -viaConnectToShape { noshape }
sroute -connect { blockPin padPin padRing corePin floatingStripe } -layerChangeRange { M1(1) LB(11) } -blockPinTarget { nearestTarget } -padPinPortConnect { allPort oneGeom } -padPinTarget { nearestTarget } -corePinTarget { firstAfterRowEnd } -floatingStripeTarget { blockring padring ring stripe ringpin blockpin followpin } -allowJogging 1 -crossoverViaLayerRange { M1(1) LB(11) } -nets { VDD VSS } -allowLayerChange 1 -blockPin useLef -targetViaLayerRange { M1(1) LB(11) }
setSrouteMode -viaConnectToShape { noshape }
sroute -connect { blockPin padPin padRing corePin floatingStripe } -layerChangeRange { M1(1) LB(11) } -blockPinTarget { nearestTarget } -padPinPortConnect { allPort oneGeom } -padPinTarget { nearestTarget } -corePinTarget { firstAfterRowEnd } -floatingStripeTarget { blockring padring ring stripe ringpin blockpin followpin } -allowJogging 1 -crossoverViaLayerRange { M1(1) LB(11) } -nets { VDD VSS } -allowLayerChange 1 -blockPin useLef -targetViaLayerRange { M1(1) LB(11) }
setPlaceMode -prerouteAsObs {1 2 3 4 5 6 7 8 9 10 11}
setPlaceMode -prerouteAsObs {1 2 3 4 5 6 7 8}
setMultiCpuUsage -localCpu 24 -cpuPerRemoteHost 1 -remoteHost 0 -keepLicense true
setDistributeHost -local
setPlaceMode -fp false
place_design
ecoPlace
ecoPlace
setRouteMode -earlyGlobalHonorMsvRouteConstraint false -earlyGlobalRoutePartitionPinGuide true
setEndCapMode -reset
setEndCapMode -boundary_tap false
setNanoRouteMode -quiet -drouteNoTaperOnOutputPin 1
setNanoRouteMode -quiet -droutePostRouteSpreadWire 1
setNanoRouteMode -quiet -droutePostRouteWidenWireRule DBLCUT_RULE
setNanoRouteMode -quiet -timingEngine {}

setUsefulSkewMode -maxSkew false -noBoundary false -useCells {C12T28SOI_LL_DLYHFM8X7_P4 C12T28SOI_LL_DLYHFM8X7_P16 C12T28SOI_LL_DLYHFM8X7_P10 C12T28SOI_LL_DLYHFM8X7_P0 C12T28SOI_LL_DLYHFM8X15_P4 C12T28SOI_LL_DLYHFM8X15_P16 C12T28SOI_LL_DLYHFM8X15_P10 C12T28SOI_LL_DLYHFM8X15_P0 C12T28SOI_LL_DLYHFM4X7_P4 C12T28SOI_LL_DLYHFM4X7_P16 C12T28SOI_LL_DLYHFM4X7_P10 C12T28SOI_LL_DLYHFM4X7_P0 C12T28SOI_LL_DLYHFM4X15_P4 C12T28SOI_LL_DLYHFM4X15_P16 C12T28SOI_LL_DLYHFM4X15_P10 C12T28SOI_LL_DLYHFM4X15_P0 C12T28SOI_LL_CNBFX94_P4 C12T28SOI_LL_CNBFX94_P16 C12T28SOI_LL_CNBFX94_P10 C12T28SOI_LL_CNBFX94_P0 C12T28SOI_LL_CNBFX7_P4 C12T28SOI_LL_CNBFX7_P16 C12T28SOI_LL_CNBFX7_P10 C12T28SOI_LL_CNBFX7_P0 C12T28SOI_LL_CNBFX70_P4 C12T28SOI_LL_CNBFX70_P16 C12T28SOI_LL_CNBFX70_P10 C12T28SOI_LL_CNBFX70_P0 C12T28SOI_LL_CNBFX59_P4 C12T28SOI_LL_CNBFX59_P16 C12T28SOI_LL_CNBFX59_P10 C12T28SOI_LL_CNBFX59_P0 C12T28SOI_LL_CNBFX52_P4 C12T28SOI_LL_CNBFX52_P16 C12T28SOI_LL_CNBFX52_P10 C12T28SOI_LL_CNBFX52_P0 C12T28SOI_LL_CNBFX4_P4 C12T28SOI_LL_CNBFX4_P16 C12T28SOI_LL_CNBFX4_P10 C12T28SOI_LL_CNBFX4_P0 C12T28SOI_LL_CNBFX44_P4 C12T28SOI_LL_CNBFX44_P16 C12T28SOI_LL_CNBFX44_P10 C12T28SOI_LL_CNBFX44_P0 C12T28SOI_LL_CNBFX38_P4 C12T28SOI_LL_CNBFX38_P16 C12T28SOI_LL_CNBFX38_P10 C12T28SOI_LL_CNBFX38_P0 C12T28SOI_LL_CNBFX30_P4 C12T28SOI_LL_CNBFX30_P16 C12T28SOI_LL_CNBFX30_P10 C12T28SOI_LL_CNBFX30_P0 C12T28SOI_LL_CNBFX22_P4 C12T28SOI_LL_CNBFX22_P16 C12T28SOI_LL_CNBFX22_P10 C12T28SOI_LL_CNBFX22_P0 C12T28SOI_LL_CNBFX15_P4 C12T28SOI_LL_CNBFX15_P16 C12T28SOI_LL_CNBFX15_P10 C12T28SOI_LL_CNBFX15_P0 C12T28SOI_LL_CNBFX133_P4 C12T28SOI_LL_CNBFX133_P16 C12T28SOI_LL_CNBFX133_P10 C12T28SOI_LL_CNBFX133_P0 C12T28SOI_LL_BFX8_P0 C12T28SOI_LL_BFX67_P0 C12T28SOI_LL_BFX50_P0 C12T28SOI_LL_BFX4_P0 C12T28SOI_LL_BFX42_P0 C12T28SOI_LL_BFX33_P0 C12T28SOI_LL_BFX25_P0 C12T28SOI_LL_BFX16_P0 C12T28SOI_LL_BFX134_P0 C12T28SOI_LL_BFX100_P0 C12T28SOI_LL_CNIVX94_P4 C12T28SOI_LL_CNIVX94_P16 C12T28SOI_LL_CNIVX94_P10 C12T28SOI_LL_CNIVX94_P0 C12T28SOI_LL_CNIVX8_P4 C12T28SOI_LL_CNIVX8_P16 C12T28SOI_LL_CNIVX8_P10 C12T28SOI_LL_CNIVX8_P0 C12T28SOI_LL_CNIVX70_P4 C12T28SOI_LL_CNIVX70_P16 C12T28SOI_LL_CNIVX70_P10 C12T28SOI_LL_CNIVX70_P0 C12T28SOI_LL_CNIVX61_P4 C12T28SOI_LL_CNIVX61_P16 C12T28SOI_LL_CNIVX61_P10 C12T28SOI_LL_CNIVX61_P0 C12T28SOI_LL_CNIVX5_P4 C12T28SOI_LL_CNIVX5_P16 C12T28SOI_LL_CNIVX5_P10 C12T28SOI_LL_CNIVX5_P0 C12T28SOI_LL_CNIVX55_P4 C12T28SOI_LL_CNIVX55_P16 C12T28SOI_LL_CNIVX55_P10 C12T28SOI_LL_CNIVX55_P0 C12T28SOI_LL_CNIVX47_P4 C12T28SOI_LL_CNIVX47_P16 C12T28SOI_LL_CNIVX47_P10 C12T28SOI_LL_CNIVX47_P0 C12T28SOI_LL_CNIVX39_P4 C12T28SOI_LL_CNIVX39_P16 C12T28SOI_LL_CNIVX39_P10 C12T28SOI_LL_CNIVX39_P0 C12T28SOI_LL_CNIVX31_P4 C12T28SOI_LL_CNIVX31_P16 C12T28SOI_LL_CNIVX31_P10 C12T28SOI_LL_CNIVX31_P0 C12T28SOI_LL_CNIVX23_P4 C12T28SOI_LL_CNIVX23_P16 C12T28SOI_LL_CNIVX23_P10 C12T28SOI_LL_CNIVX23_P0 C12T28SOI_LL_CNIVX16_P4 C12T28SOI_LL_CNIVX16_P16 C12T28SOI_LL_CNIVX16_P10 C12T28SOI_LL_CNIVX16_P0 C12T28SOI_LL_CNIVX133_P4 C12T28SOI_LL_CNIVX133_P16 C12T28SOI_LL_CNIVX133_P10 C12T28SOI_LL_CNIVX133_P0 C12T28SOI_LL_IVX8_P0 C12T28SOI_LL_IVX6_P0 C12T28SOI_LL_IVX67_P0 C12T28SOI_LL_IVX58_P0 C12T28SOI_LL_IVX50_P0 C12T28SOI_LL_IVX4_P0 C12T28SOI_LL_IVX33_P0 C12T28SOI_LL_IVX25_P0 C12T28SOI_LL_IVX17_P0 C12T28SOI_LL_IVX134_P0 C12T28SOI_LL_IVX100_P0} -maxAllowedDelay 1
setPlaceMode -reset
setPlaceMode -congEffort auto -timingDriven 1 -clkGateAware 1 -powerDriven 0 -ignoreScan 1 -reorderScan 1 -ignoreSpare 0 -placeIOPins 1 -moduleAwareSpare 0 -preserveRouting 1 -rmAffectedRouting 0 -checkRoute 0 -swapEEQ 0
setRouteMode -earlyGlobalHonorMsvRouteConstraint false -earlyGlobalRoutePartitionPinGuide true
setEndCapMode -reset
setEndCapMode -boundary_tap false
setUsefulSkewMode -maxSkew false -noBoundary false -useCells {C12T28SOI_LL_DLYHFM8X7_P4 C12T28SOI_LL_DLYHFM8X7_P16 C12T28SOI_LL_DLYHFM8X7_P10 C12T28SOI_LL_DLYHFM8X7_P0 C12T28SOI_LL_DLYHFM8X15_P4 C12T28SOI_LL_DLYHFM8X15_P16 C12T28SOI_LL_DLYHFM8X15_P10 C12T28SOI_LL_DLYHFM8X15_P0 C12T28SOI_LL_DLYHFM4X7_P4 C12T28SOI_LL_DLYHFM4X7_P16 C12T28SOI_LL_DLYHFM4X7_P10 C12T28SOI_LL_DLYHFM4X7_P0 C12T28SOI_LL_DLYHFM4X15_P4 C12T28SOI_LL_DLYHFM4X15_P16 C12T28SOI_LL_DLYHFM4X15_P10 C12T28SOI_LL_DLYHFM4X15_P0 C12T28SOI_LL_CNBFX94_P4 C12T28SOI_LL_CNBFX94_P16 C12T28SOI_LL_CNBFX94_P10 C12T28SOI_LL_CNBFX94_P0 C12T28SOI_LL_CNBFX7_P4 C12T28SOI_LL_CNBFX7_P16 C12T28SOI_LL_CNBFX7_P10 C12T28SOI_LL_CNBFX7_P0 C12T28SOI_LL_CNBFX70_P4 C12T28SOI_LL_CNBFX70_P16 C12T28SOI_LL_CNBFX70_P10 C12T28SOI_LL_CNBFX70_P0 C12T28SOI_LL_CNBFX59_P4 C12T28SOI_LL_CNBFX59_P16 C12T28SOI_LL_CNBFX59_P10 C12T28SOI_LL_CNBFX59_P0 C12T28SOI_LL_CNBFX52_P4 C12T28SOI_LL_CNBFX52_P16 C12T28SOI_LL_CNBFX52_P10 C12T28SOI_LL_CNBFX52_P0 C12T28SOI_LL_CNBFX4_P4 C12T28SOI_LL_CNBFX4_P16 C12T28SOI_LL_CNBFX4_P10 C12T28SOI_LL_CNBFX4_P0 C12T28SOI_LL_CNBFX44_P4 C12T28SOI_LL_CNBFX44_P16 C12T28SOI_LL_CNBFX44_P10 C12T28SOI_LL_CNBFX44_P0 C12T28SOI_LL_CNBFX38_P4 C12T28SOI_LL_CNBFX38_P16 C12T28SOI_LL_CNBFX38_P10 C12T28SOI_LL_CNBFX38_P0 C12T28SOI_LL_CNBFX30_P4 C12T28SOI_LL_CNBFX30_P16 C12T28SOI_LL_CNBFX30_P10 C12T28SOI_LL_CNBFX30_P0 C12T28SOI_LL_CNBFX22_P4 C12T28SOI_LL_CNBFX22_P16 C12T28SOI_LL_CNBFX22_P10 C12T28SOI_LL_CNBFX22_P0 C12T28SOI_LL_CNBFX15_P4 C12T28SOI_LL_CNBFX15_P16 C12T28SOI_LL_CNBFX15_P10 C12T28SOI_LL_CNBFX15_P0 C12T28SOI_LL_CNBFX133_P4 C12T28SOI_LL_CNBFX133_P16 C12T28SOI_LL_CNBFX133_P10 C12T28SOI_LL_CNBFX133_P0 C12T28SOI_LL_BFX8_P0 C12T28SOI_LL_BFX67_P0 C12T28SOI_LL_BFX50_P0 C12T28SOI_LL_BFX4_P0 C12T28SOI_LL_BFX42_P0 C12T28SOI_LL_BFX33_P0 C12T28SOI_LL_BFX25_P0 C12T28SOI_LL_BFX16_P0 C12T28SOI_LL_BFX134_P0 C12T28SOI_LL_BFX100_P0 C12T28SOI_LL_CNIVX94_P4 C12T28SOI_LL_CNIVX94_P16 C12T28SOI_LL_CNIVX94_P10 C12T28SOI_LL_CNIVX94_P0 C12T28SOI_LL_CNIVX8_P4 C12T28SOI_LL_CNIVX8_P16 C12T28SOI_LL_CNIVX8_P10 C12T28SOI_LL_CNIVX8_P0 C12T28SOI_LL_CNIVX70_P4 C12T28SOI_LL_CNIVX70_P16 C12T28SOI_LL_CNIVX70_P10 C12T28SOI_LL_CNIVX70_P0 C12T28SOI_LL_CNIVX61_P4 C12T28SOI_LL_CNIVX61_P16 C12T28SOI_LL_CNIVX61_P10 C12T28SOI_LL_CNIVX61_P0 C12T28SOI_LL_CNIVX5_P4 C12T28SOI_LL_CNIVX5_P16 C12T28SOI_LL_CNIVX5_P10 C12T28SOI_LL_CNIVX5_P0 C12T28SOI_LL_CNIVX55_P4 C12T28SOI_LL_CNIVX55_P16 C12T28SOI_LL_CNIVX55_P10 C12T28SOI_LL_CNIVX55_P0 C12T28SOI_LL_CNIVX47_P4 C12T28SOI_LL_CNIVX47_P16 C12T28SOI_LL_CNIVX47_P10 C12T28SOI_LL_CNIVX47_P0 C12T28SOI_LL_CNIVX39_P4 C12T28SOI_LL_CNIVX39_P16 C12T28SOI_LL_CNIVX39_P10 C12T28SOI_LL_CNIVX39_P0 C12T28SOI_LL_CNIVX31_P4 C12T28SOI_LL_CNIVX31_P16 C12T28SOI_LL_CNIVX31_P10 C12T28SOI_LL_CNIVX31_P0 C12T28SOI_LL_CNIVX23_P4 C12T28SOI_LL_CNIVX23_P16 C12T28SOI_LL_CNIVX23_P10 C12T28SOI_LL_CNIVX23_P0 C12T28SOI_LL_CNIVX16_P4 C12T28SOI_LL_CNIVX16_P16 C12T28SOI_LL_CNIVX16_P10 C12T28SOI_LL_CNIVX16_P0 C12T28SOI_LL_CNIVX133_P4 C12T28SOI_LL_CNIVX133_P16 C12T28SOI_LL_CNIVX133_P10 C12T28SOI_LL_CNIVX133_P0 C12T28SOI_LL_IVX8_P0 C12T28SOI_LL_IVX6_P0 C12T28SOI_LL_IVX67_P0 C12T28SOI_LL_IVX58_P0 C12T28SOI_LL_IVX50_P0 C12T28SOI_LL_IVX4_P0 C12T28SOI_LL_IVX33_P0 C12T28SOI_LL_IVX25_P0 C12T28SOI_LL_IVX17_P0 C12T28SOI_LL_IVX134_P0 C12T28SOI_LL_IVX100_P0} -maxAllowedDelay 1
setPlaceMode -fp false
place_design
setOptMode -fixCap true -fixTran true -fixFanoutLoad true
optDesign -preCTS

