# Open a Terminal in ~/dse_thesis/hls_syn folder. Then lunch:
# source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools.sh
# catapult -shell -f <name_of_this_script>.tcl

# This script will: launch Catapult HLS many times to synthesize 
# the C/C++ code provided in CXX_NAME with different hardware knobs,
# such as input/output channels and directives (unrolling, pipelining, ...);
# save each generated RTL file in the SYNOPSYS_OUTPUT_DIR
# to be ready for the following logic synthesis with Synopsys Design Compiler.


#flow run /DesignCompiler/dc_shell ./power_conv2d_m4_v10_reconf.vhdl.dc vhdl
#flow run /DesignCompiler/dc_shell ./rtl.vhdl.dc vhdl
exec touch catapult_start.check
#options set Architectural/DesignGoal $GOAL
options set Flows/PowerAnalysis/SWITCHING_ACTIVITY_TYPE saif
options set Flows/DesignCompiler/CustomScriptDirPath /home/thesis/francesco.ilacqua/dse_thesis/dc_scripts_4_catapult

#go extract
#directive set -/USE_MODES/a/PWR_OPT_WEIGHT 1.0
#directive set -/USE_MODES/a/PWR_ACTIVITY_TIME {{} {} 1 ms}
#directive set -/USE_MODES/a/PWR_CLOCK_MODE {clk default}
#go power

set WORK_DIR [ file dirname [ file normalize [ info script ] ] ]

set res_dir $WORK_DIR/../../../0_src

# CAMBIARE
#set SRC_DIR $WORK_DIR_old/../../0_src/src_conv2d_m4_v10
set SRC_DIR_ $res_dir/$SRC_DIR


set CATAPULT_OUTPUT_DIR ./catapult_syn_final
exec mkdir -p $CATAPULT_OUTPUT_DIR
set SYNOPSYS_OUTPUT_DIR ../syn_st_acc_journalA/src
exec mkdir -p $SYNOPSYS_OUTPUT_DIR
set MUL_LIB_NAME st_multipliers_lib_ccore_journalA

# CAMBIARE
##set CXX_NAME   conv2d_m4_v10_reconf
set CXX_NAME_2 conv2d_m4_v10_standard
set ACC_TYPE 0

# CAMBIARE
set DEBUG     0
set TB_TYPE   1
set INT_PREC  0
set FILE_PATH 3

# CAMBIARE
#set MUL_LIST {gautschi}
set NUM_ITER_0 [llength $MUL_LIST]
# For debugging uncomment the following
#set NUM_ITER_0 1

# CAMBIARE
set CATAPULT_GOAL $GOAL
#set CATAPULT_GOAL Area

# CAMBIARE
#set FREQ_LIST {100 200 300 400 500 600 700 800 900 1000}
#set CLK_HIGH_TIME_LIST {5 2.5 1.665 1.25 1 0.835 0.715 0.625 0.555 0.5}
#set FREQ 100
#set TCLK 1.6667
#set CLK_HIGH_TIME 0.835
#set FREQ 1000
# CAMBIARE
#set NUM_FREQ [llength $FREQ_LIST]
set MAX_INPUT_CHANNELS_LIST   $INCH 
set NUM_ITER_1 [llength $MAX_INPUT_CHANNELS_LIST]
#set NUM_ITER_1 1
set MAX_OUTPUT_CHANNELS_LIST  $OUTCH 
set NUM_ITER_2 [llength $MAX_OUTPUT_CHANNELS_LIST]
#set NUM_ITER_2 1

# CAMBIARE
set ACC_BITWIDTH              28
set OUT_BITWIDTH_16x          16
set OUTBUFF_BITWIDTH          [expr {$ACC_BITWIDTH - $OUT_BITWIDTH_16x}]
set W_CROSS_BITWIDTH          35
set SF_IN_W_TOT_BITWIDTH      28
set BIASQ_SCALED_TOT_BITWIDTH 28
set SF_OUT_INV_TOT_BITWIDTH   28
set Z_BITWIDTH                18

# CAMBIARE
set CSIM   0
set RTLSIM 0

#temp-dir location
set TMP_DIR $WORK_DIR/tmp_dir_conv2d

exec cp -r $SRC_DIR_ $WORK_DIR/tmp_src
set SRC_DIR_ $WORK_DIR/tmp_src

exec mkdir -p $TMP_DIR
exec rm -rf $TMP_DIR/*


exec cp $SRC_DIR_/defs.h $TMP_DIR/defs_orig.h

#exec cp $res_dir/$SRC_DIR_/defs.h $TMP_DIR/defs_orig.h
exec awk                                {{if ($0 ~ /define/&&/[//]/)  {sub(/\/\//, "\n//", $0); print $0} else {print} }}             $TMP_DIR/defs_orig.h > $TMP_DIR/defs_mod1.h
exec awk -v var=$DEBUG                  {{if ($0 ~ /define/&&/DEBUG/     && $0 !~ /!|=/)   {NF--; print $0 "     " var} else {print} }}  $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h
exec awk -v var=$TB_TYPE                {{if ($0 ~ /define/&&/TB_TYPE/   && $0 !~ /!|=/)   {NF--; print $0 "   " var}   else {print} }}  $TMP_DIR/defs_mod2.h > $TMP_DIR/defs_mod1.h
exec awk -v var=$ACC_TYPE               {{if ($0 ~ /define/&&/ACC_TYPE/  && $0 !~ /!|=|:/) {NF--; print $0 "   " var}   else {print} }}  $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h
exec awk -v var=$INT_PREC               {{if ($0 ~ /define/&&/INT_PREC/  && $0 !~ /!|=/)   {NF--; print $0 "  " var}    else {print} }}  $TMP_DIR/defs_mod2.h > $TMP_DIR/defs_mod1.h
exec awk -v var=$FILE_PATH              {{if ($0 ~ /define/&&/FILE_PATH/ && $0 !~ /!|=/)   {NF--; print $0 " " var}     else {print} }}  $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h

exec cp $TMP_DIR/defs_mod2.h $SRC_DIR_/defs.h
exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
exec awk                                {{if ($0 ~ /define/&&/[//]/)  {sub(/\/\//, "\n//", $0); print $0} else {print} }}             $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h

exec cp $TMP_DIR/defs_synthesis_mod1.h $SRC_DIR_/defs_synthesis.h


for {set mul 0} {$mul < $NUM_ITER_0} {incr mul} {

  set MUL_NAME [lindex $MUL_LIST $mul]
	

  if {$MUL_NAME != "hls"} {
    exec cp $SRC_DIR_/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
    exec awk -v var=#pragma\ map_to_operator\ "multiplier_${MUL_NAME}_noioreg"   {{if ($0 ~ /#pragma/&&/map_to_operator/)   {NF=0; print $0 var}                                else {print} }}  $TMP_DIR/${CXX_NAME}_orig.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
    exec awk -v var=void\ multiplier_${MUL_NAME}_noioreg\(uint3\ CTRL,           {{if ($0 ~ /void/&&/CTRL/)                 {NF=0; print $0 var}                                else {print} }}  $TMP_DIR/${CXX_NAME}_mod1.cpp > $TMP_DIR/${CXX_NAME}_mod2.cpp
    exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG1,\ a,\ b,\ product)\;  {{if ($0 ~ /CONFIG1/&&/a/&&/b/&&/product/) {NF=0; print $0 "                            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_mod2.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
    exec cp $TMP_DIR/${CXX_NAME}_mod1.cpp $SRC_DIR_/${CXX_NAME}.cpp
  } elseif {$MUL_NAME == "hls"} {
    exec cp $SRC_DIR_/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
    exec awk -v var=//#pragma\ map_to_operator\ "multiplier_${MUL_NAME}_noioreg"  {{if ($0 ~ /#pragma/&&/map_to_operator/)   {NF=0; print $0 var}                                else {print} }}  $TMP_DIR/${CXX_NAME}_orig.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
    exec awk -v var=void\ multiplier_${MUL_NAME}_noioreg\(uint3\ CTRL,            {{if ($0 ~ /void/&&/CTRL/)                 {NF=0; print $0 var}                                else {print} }}  $TMP_DIR/${CXX_NAME}_mod1.cpp > $TMP_DIR/${CXX_NAME}_mod2.cpp
    exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG1,\ a,\ b,\ product)\;   {{if ($0 ~ /CONFIG1/&&/a/&&/b/&&/product/) {NF=0; print $0 "                            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_mod2.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
    exec cp $TMP_DIR/${CXX_NAME}_mod1.cpp $SRC_DIR_/${CXX_NAME}.cpp
  }

  for {set mci 0} {$mci < $NUM_ITER_1} {incr mci} {
      
    set MAX_INPUT_CHANNELS [lindex $MAX_INPUT_CHANNELS_LIST $mci]

    #define TYPE_NEW_IN_CH                uint4          // ceil(log2(MAX_INPUT_CHANNELS)) + 1 (to be safe)
    set TYPE_NEW_IN_CH_BITWIDTH [expr {int(ceil(log10($MAX_INPUT_CHANNELS) / 0.301030) + 1)}]
    set TYPE_NEW_IN_CH uint$TYPE_NEW_IN_CH_BITWIDTH

    exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
    exec awk -v var=$MAX_INPUT_CHANNELS  {{if ($0 ~ /define/&&/MAX_INPUT_CHANNELS/ && $0 !~ /log2|SIZE/)    {NF--; print $0 "            " var}     else {print} }}  $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
    exec awk -v var=$TYPE_NEW_IN_CH      {{if ($0 ~ /define/&&/TYPE_NEW_IN_CH/     && $0 !~ /TYPE_FOR_CI/) {NF--; print $0 "                " var} else {print} }}  $TMP_DIR/defs_synthesis_mod1.h > $TMP_DIR/defs_synthesis_mod2.h
    exec cp $TMP_DIR/defs_synthesis_mod2.h $SRC_DIR_/defs_synthesis.h
    

    for {set moc 0} {$moc < $NUM_ITER_2} {incr moc} {
    
      set MAX_OUTPUT_CHANNELS [lindex $MAX_OUTPUT_CHANNELS_LIST $moc]

      #define TYPE_NEW_OUT_CH               uint5           // ceil(log2(MAX_OUTPUT_CHANNELS)) + 1 (to be safe)
      set TYPE_NEW_OUT_CH_BITWIDTH [expr {int(ceil(log10($MAX_OUTPUT_CHANNELS) / 0.301030) + 1)}]
      set TYPE_NEW_OUT_CH uint$TYPE_NEW_OUT_CH_BITWIDTH

      exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
      exec awk -v var=$MAX_OUTPUT_CHANNELS  {{if ($0 ~ /define/&&/MAX_OUTPUT_CHANNELS/ && $0 !~ /log2|SIZE/)   {NF--; print $0 "           " var}     else {print} }}  $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
      exec awk -v var=$TYPE_NEW_OUT_CH      {{if ($0 ~ /define/&&/TYPE_NEW_OUT_CH/     && $0 !~ /TYPE_FOR_CO/) {NF--; print $0 "               " var} else {print} }}  $TMP_DIR/defs_synthesis_mod1.h > $TMP_DIR/defs_synthesis_mod2.h
      exec cp $TMP_DIR/defs_synthesis_mod2.h $SRC_DIR_/defs_synthesis.h

      set SOL_DIR $CATAPULT_OUTPUT_DIR
      set RTL_DIR ${CXX_NAME}_${MUL_NAME}_inch${MAX_INPUT_CHANNELS}_outch${MAX_OUTPUT_CHANNELS}
      #set REPORT_FN ${CATAPULT_OUTPUT_DIR}/report_${CXX_NAME}_${MUL_NAME}_inch${MAX_INPUT_CHANNELS}_outch${MAX_OUTPUT_CHANNELS}.txt
	set REPORT_FN report.txt

      set SOL_NAME Catapult_${CXX_NAME}_${MUL_NAME}_inch${MAX_INPUT_CHANNELS}_outch${MAX_OUTPUT_CHANNELS}

      exec rm -rf $SOL_DIR/$SOL_NAME
      project new -directory $SOL_DIR/$SOL_NAME

      # HIERARCHY
      solution file add $SRC_DIR_/defs.h           -exclude true
      solution file add $SRC_DIR_/defs_synthesis.h -exclude true
      solution file add $SRC_DIR_/tb_top_v2c.cpp   -exclude true
      solution file add $SRC_DIR_/$CXX_NAME.cpp
      solution file add $SRC_DIR_/$CXX_NAME_2.cpp -exclude true
      solution design set $CXX_NAME -top
      go compile

      # LIBRARIES
      solution library add ccs_sample_mem -- -rtlsyntool DesignCompiler -vendor STMicroelectronics -technology {CMOS FDSOI 28 nm}
      solution library add C28SOI_SC_12_CORE_LL_dc
      solution library add ccs_ram_sync_quadport
      solution library add $MUL_LIB_NAME
      go libraries

      # MAPPING
      set TCLK [expr {double(1000) / $FREQ}]
      set CLK_HIGH_TIME [expr {$TCLK / 2}]
      set CLK_FLAG [expr "{clk {-CLOCK_PERIOD $TCLK -CLOCK_EDGE rising -CLOCK_HIGH_TIME $CLK_HIGH_TIME -CLOCK_OFFSET 0.000000 -CLOCK_UNCERTAINTY 0.0 -RESET_KIND sync -RESET_SYNC_NAME rst -RESET_SYNC_ACTIVE high -RESET_ASYNC_NAME arst_n -RESET_ASYNC_ACTIVE low -ENABLE_NAME {} -ENABLE_ACTIVE high}}"]
      directive set -CLOCKS $CLK_FLAG
      go assembly
	
	#look-here
	directive set /conv2d_m4_v10_reconf -EFFORT_LEVEL high
	directive set /conv2d_m4_v10_reconf -INPUT_DELAY [expr {double(1000)/$FREQ*0.1} ]
	directive set /conv2d_m4_v10_reconf -OUTPUT_DELAY [expr {double(1000)/$FREQ*0.1} ]
      # ARCHITETURE

	#look here
	#set input_model ccs_ioport.ccs_in_rdy
	#set input_model ccs_ram_sync_quadport.ccs_ram_sync_quadport
	set input_model	ccs_sample_mem.ccs_ram_sync_singleport

      directive set /$CXX_NAME/INPUT_HH:rsc  -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/INPUT_HL:rsc  -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/INPUT_LH:rsc  -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/INPUT_LL:rsc  -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/WEIGHT_HH:rsc -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/WEIGHT_HL:rsc -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/WEIGHT_LH:rsc -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/WEIGHT_LL:rsc -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/OUT:rsc       -MAP_TO_MODULE $input_model
      directive set /$CXX_NAME/OUTBUFF:rsc   -MAP_TO_MODULE $input_model

      directive set /$CXX_NAME/INPUT_HH  -WORD_WIDTH 4
      directive set /$CXX_NAME/INPUT_HL  -WORD_WIDTH 4
      directive set /$CXX_NAME/INPUT_LH  -WORD_WIDTH 4
      directive set /$CXX_NAME/INPUT_LL  -WORD_WIDTH 4
      directive set /$CXX_NAME/WEIGHT_HH -WORD_WIDTH 4
      directive set /$CXX_NAME/WEIGHT_HL -WORD_WIDTH 4
      directive set /$CXX_NAME/WEIGHT_LH -WORD_WIDTH 4
      directive set /$CXX_NAME/WEIGHT_LL -WORD_WIDTH 4
      directive set /$CXX_NAME/OUT       -WORD_WIDTH $OUT_BITWIDTH_16x
      directive set /$CXX_NAME/OUTBUFF   -WORD_WIDTH $OUTBUFF_BITWIDTH
      
      directive set /$CXX_NAME/WEIGHT_HH:rsc -INTERLEAVE $MAX_OUTPUT_CHANNELS
      directive set /$CXX_NAME/WEIGHT_HL:rsc -INTERLEAVE $MAX_OUTPUT_CHANNELS
      directive set /$CXX_NAME/WEIGHT_LH:rsc -INTERLEAVE $MAX_OUTPUT_CHANNELS
      directive set /$CXX_NAME/WEIGHT_LL:rsc -INTERLEAVE $MAX_OUTPUT_CHANNELS
      directive set /$CXX_NAME/OUT:rsc       -INTERLEAVE $MAX_OUTPUT_CHANNELS
      directive set /$CXX_NAME/OUTBUFF:rsc   -INTERLEAVE $MAX_OUTPUT_CHANNELS

      directive set /$CXX_NAME/core -DESIGN_GOAL $CATAPULT_GOAL

      # CAMBIARE
      directive set /$CXX_NAME/core/new_out_ch_for     -PIPELINE_INIT_INTERVAL 1
	
	#pipeline killer
	#look-here
      #directive set /$CXX_NAME/core/in_h_for           -PIPELINE_INIT_INTERVAL 1
      #directive set /$CXX_NAME/core/in_w_for           -PIPELINE_INIT_INTERVAL 1

      directive set /$CXX_NAME/core/k_h_for            -PIPELINE_INIT_INTERVAL 1
      directive set /$CXX_NAME/core/k_w_for            -PIPELINE_INIT_INTERVAL 1  

      # CAMBIARE
      if {$MAX_INPUT_CHANNELS > 1} {
        directive set /$CXX_NAME/core/ci_for           -PIPELINE_INIT_INTERVAL 1
      }

      # CAMBIARE
      if {$MAX_OUTPUT_CHANNELS > 1} {
        directive set /$CXX_NAME/core/final_output:rsc          -MAP_TO_MODULE {[Register]}
        directive set /$CXX_NAME/core/output_acc:rsc            -MAP_TO_MODULE {[Register]}
        directive set /$CXX_NAME/core/outputq_quantized_4x:rsc  -MAP_TO_MODULE {[Register]}
        directive set /$CXX_NAME/core/outputq_quantized_8x:rsc  -MAP_TO_MODULE {[Register]}
        directive set /$CXX_NAME/core/outputq_quantized_16x:rsc -MAP_TO_MODULE {[Register]}

        directive set /$CXX_NAME/core/co_for           -UNROLL yes

        directive set /$CXX_NAME/core/init_for         -PIPELINE_INIT_INTERVAL 1
        directive set /$CXX_NAME/core/wb_for           -PIPELINE_INIT_INTERVAL 1
        directive set /$CXX_NAME/core/q_for            -PIPELINE_INIT_INTERVAL 1
      }

      directive set /$CXX_NAME/IN_HEIGHT:rsc                     -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/IN_WIDTH:rsc                      -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/NEW_IN_CH:rsc                     -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/K_SIZE_HEIGHT:rsc                 -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/K_SIZE_WIDTH:rsc                  -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/K_STRIDE_HEIGHT_INT:rsc           -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/K_STRIDE_WIDTH_INT:rsc            -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/PAD_TOP:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/PAD_BOTTOM:rsc                    -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/PAD_LEFT:rsc                      -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/PAD_RIGHT:rsc                     -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/PAD_VALUE:rsc                     -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/OUT_HEIGHT:rsc                    -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/OUT_WIDTH:rsc                     -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/RST_OUT_ACC:rsc                   -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/EN_QUANTIZATION:rsc               -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/CONFIG1:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/CONFIG2:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/EN_RELU:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/OUT_CH:rsc                        -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/WEIGHTS_CROSSPRODUCT:rsc          -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/SCALING_FACTOR_INPUTS_WEIGHTS:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/BIASQ_SCALED:rsc                  -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/SCALING_FACTOR_OUT_INVERSE:rsc    -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/Z_O2:rsc                          -MAP_TO_MODULE ccs_ioport.ccs_in_rdy

      go architect

      project save

      # RESOURCES
      # CAMBIARE
      set W_CROSS_BITWIDTH_mod          [expr $W_CROSS_BITWIDTH          * $MAX_OUTPUT_CHANNELS]
      set SF_IN_W_TOT_BITWIDTH_mod      [expr $SF_IN_W_TOT_BITWIDTH      * $MAX_OUTPUT_CHANNELS]
      set BIASQ_SCALED_TOT_BITWIDTH_mod [expr $BIASQ_SCALED_TOT_BITWIDTH * $MAX_OUTPUT_CHANNELS]

      if { ($MUL_NAME != "hls") && ($CXX_NAME != "conv2d_m4_v10_standard") } {
        # CAMBIARE
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(9,5)   -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(10,5)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(11,$TYPE_NEW_IN_CH_BITWIDTH)       -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(16,3)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(17,3)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(18,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(19,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(20,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(21,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(22,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(23,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(24,16) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(27,5)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(28,5)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(29,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(30,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(31,3)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(32,2)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(33,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(34,$TYPE_NEW_OUT_CH_BITWIDTH)      -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(35,$W_CROSS_BITWIDTH_mod)          -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(36,$SF_IN_W_TOT_BITWIDTH_mod)      -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(37,$BIASQ_SCALED_TOT_BITWIDTH_mod) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(38,$SF_OUT_INV_TOT_BITWIDTH)       -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(39,$Z_BITWIDTH)                    -REGISTER_INPUT true
        
      } else {
        #if { ($MUL_NAME == "hls") && ($CXX_NAME == "conv2d_m4_v10_standard") } {  
      	# CAMBIARE
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(5,5)   -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(6,5)   -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(7,$TYPE_NEW_IN_CH_BITWIDTH)        -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(12,3)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(13,3)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(14,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(15,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(16,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(17,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(18,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(19,4)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(20,16) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(23,5)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(24,5)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(25,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(26,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(27,3)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(28,2)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(29,1)  -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(30,$TYPE_NEW_OUT_CH_BITWIDTH)      -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(31,$W_CROSS_BITWIDTH_mod)          -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(32,$SF_IN_W_TOT_BITWIDTH_mod)      -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(33,$BIASQ_SCALED_TOT_BITWIDTH_mod) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(34,$SF_OUT_INV_TOT_BITWIDTH)       -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(35,$Z_BITWIDTH)                    -REGISTER_INPUT true        
        
      }

      # SCHEDULE
      go allocate

      # RTL
      go extract

	if { ( $power_pro == 1 ) } {
	directive set -/USE_MODES/base/PWR_OPT_WEIGHT 1.0
	directive set -/USE_MODES/base/PWR_ACTIVITY_TIME {{} {} {} {}}
	directive set -/USE_MODES/base/PWR_CLOCK_MODE {clk default}
	go power
	flow run /PowerAnalysis/report_post_pwropt_VHDL
	}

	set path_c $SOL_DIR/$SOL_NAME/$CXX_NAME.v1

	if { ( $dc_int_rtl == 1 ) ||  ( $dc_int_rtl == 3 ) } {
		set DC_run 1
		flow run /DesignCompiler/dc_shell ./concat_rtl.vhdl.dc vhdl 
		file rename $path_c/gate_synthesis_dc/reports $path_c/gate_synthesis_dc/base_reports
		file rename $path_c/gate.dc.vhdl.v 	$path_c/base_gate.dc.vhdl.v
		file rename $path_c/gate.dc.vhdl.sdc 	$path_c/base_gate.dc.vhdl.sdc
		file rename $path_c/gate.dc.vhdl.sdf 	$path_c/base_gate.dc.vhdl.sdf

	 }
	if { ( ( $dc_int_rtl == 2 ) || ( $dc_int_rtl == 3 ) ) && ( $power_pro == 1 ) } {
		set DC_run 2
		flow run /DesignCompiler/dc_shell ./concat_power_conv2d_m4_v10_reconf.vhdl.dc vhdl 
		file rename $path_c/gate_synthesis_dc/reports $path_c/gate_synthesis_dc/power_reports
		file rename $path_c/gate.dc.vhdl.v 	$path_c/power_gate.dc.vhdl.v
		file rename $path_c/gate.dc.vhdl.sdc 	$path_c/power_gate.dc.vhdl.sdc
		file rename $path_c/gate.dc.vhdl.sdf 	$path_c/power_gate.dc.vhdl.sdf
	  }

	# Open a file for writing
	set file_handle [open "catapult_report.check" w]

	# Write the variable value to the file
	puts $file_handle $path_c

	# Close the file
	close $file_handle
		
      project save

      ##file mkdir $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/
      # LUT
      #exec cp -rf $SOL_DIR/$SOL_NAME/td_ccore_solutions $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/
      ##file copy -force $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/rtl.vhdl $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/rtl_${RTL_DIR}.vhdl
	#aggiungere sdc

      if {$CSIM == "1"} {
        flow run /SCVerify/launch_make ./scverify/Verify_orig_cxx_osci.mk {} SIMTOOL=osci sim
      } elseif {$RTLSIM == "1"} {
        flow package option set /SCVerify/TB_STACKSIZE 64000000000
        flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim simgui
      }
	

      #project report -filename $REPORT_FN -area 1 -bom 1 -clock 1 -loops 1 -memories 1 -registers 1 -summary 1 -timing 1
      project report -filename $REPORT_FN -all
      #exec touch catapult_report.check
      # Look at "post-assignment area" to see the same value of Catapult's Table
	
	#go synth
	#flow run /DesignCompiler/dc_shell ./rtl.vhdl.dc vhdl
     # project close

    }

  }


exec rm -rf $TMP_DIR
exec rm -rf tmp*
}
quit
