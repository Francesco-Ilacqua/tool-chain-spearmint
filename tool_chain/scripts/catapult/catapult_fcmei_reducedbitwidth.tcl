# Open a Terminal in ~/dse_thesis/hls_syn folder. Then lunch:
# source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools.sh
# catapult -shell -f <name_of_this_script>.tcl

# This script will: launch Catapult HLS many times to synthesize 
# the C/C++ code provided in CXX_NAME with different hardware knobs,
# such as input/output channels and directives (unrolling, pipelining, ...);
# save each generated RTL file in the SYNOPSYS_OUTPUT_DIR
# to be ready for the following logic synthesis with Synopsys Design Compiler.

set time_start [clock  seconds]
set formatted_time [clock format [clock seconds] -format "%Y-%m-%d %H:%M:%S"]

set FREQ $CatapultFreq
exec touch catapult_start.check
#options set Architectural/DesignGoal $GOAL
options set Flows/PowerAnalysis/SWITCHING_ACTIVITY_TYPE saif
options set Flows/DesignCompiler/CustomScriptDirPath /home/thesis/francesco.ilacqua/dse_thesis/dc_scripts_4_catapult
options set General/BranchOnChange {Never branch}


set WORK_DIR [ file dirname [ file normalize [ info script ] ] ]

# CAMBIARE
set SRC_DIR src_fcmei_v3
set res_dir $WORK_DIR/../../../0_src
puts $res_dir
set SRC_DIR_ $res_dir/$SRC_DIR

set CATAPULT_OUTPUT_DIR ./catapult_syn_final; #_journalA
#exec mkdir -p $CATAPULT_OUTPUT_DIR
set SYNOPSYS_OUTPUT_DIR ../syn_st_acc_journalA/src
#exec mkdir -p $SYNOPSYS_OUTPUT_DIR
set MUL_LIB_NAME st_multipliers_lib_ccore_journalA

# CAMBIARE
#set CXX_NAME   fcmei_v3_reconf_reducedbitwidth
#set CXX_NAME_2 fcmei_v3_standard_reducedbitwidth
set ACC_TYPE 0

# CAMBIARE
set DEBUG     0
set TB_TYPE   1
set INT_PREC  0
set FILE_PATH 4
# TODO : set file path 2 ???



# CAMBIARE
#inported from tool_chain
#set MUL_LIST {gautschi lin zhang mei mei_addbeh casu hlsccoremanual hls}
set NUM_ITER_0 [llength $MUL_LIST]
# For debugging uncomment the following
#set NUM_ITER_0 1
#set START_MUL casu
set START_MUL $MUL_LIST

# CAMBIARE
set CATAPULT_GOAL $GOAL; #Latency
#set CATAPULT_GOAL Area

# CAMBIARE
set FREQ_LIST $FREQ
#set FREQ_LIST {100 200 300 400 500 600 700 800 900 1000}
set NUM_ITER_4 [llength $FREQ_LIST]
set START_FREQ $FREQ

# CAMBIARE
set MAX_INPUT_ACTIVATIONS_LIST $INCH 
#set MAX_INPUT_ACTIVATIONS_LIST {256 512 1024}
set NUM_ITER_1 [llength $MAX_INPUT_ACTIVATIONS_LIST]
#set NUM_ITER_1 1
set START_IN $INCH

#set MAX_OUTPUT_NEURONS_LIST {4 8 16 32}
set MAX_OUTPUT_NEURONS_LIST $OUTCH 
set NUM_ITER_2 [llength $MAX_OUTPUT_NEURONS_LIST]
#set NUM_ITER_2 1
set START_OUT $OUTCH

# CAMBIARE
set START_CNT 0
puts "START_CNT=${START_CNT}"

# CAMBIARE
set ACC_BITWIDTH              28
set OUT_BITWIDTH_16x          16
set OUTBUFF_BITWIDTH          [expr {$ACC_BITWIDTH - $OUT_BITWIDTH_16x}]
set W_CROSS_BITWIDTH          28
set SF_IN_W_TOT_BITWIDTH      28
set BIASQ_SCALED_TOT_BITWIDTH 28
set SF_OUT_INV_TOT_BITWIDTH   18
set Z_BITWIDTH                18

# CAMBIARE
set DIV ""; #98

# CAMBIARE
set CSIM   0
set RTLSIM 0


set TMP_DIR $WORK_DIR/tmp_dir_fcmei

exec cp -r $SRC_DIR_ $WORK_DIR/tmp_src
set SRC_DIR_ $WORK_DIR/tmp_src

exec mkdir -p $TMP_DIR
exec rm -rf $TMP_DIR/*

exec cp $SRC_DIR_/defs.h $TMP_DIR/defs_orig.h

#exec cp $WORK_DIR/$SRC_DIR/defs.h $TMP_DIR/defs_orig.h
exec awk                                {{if ($0 ~ /define/&&/[//]/)  {sub(/\/\//, "\n//", $0); print $0} else {print} }}             $TMP_DIR/defs_orig.h > $TMP_DIR/defs_mod1.h
exec awk -v var=$DEBUG                  {{if ($0 ~ /define/&&/DEBUG/     && $0 !~ /!|=/)   {NF--; print $0 "     " var} else {print} }}  $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h
exec awk -v var=$TB_TYPE                {{if ($0 ~ /define/&&/TB_TYPE/   && $0 !~ /!|=/)   {NF--; print $0 "   " var}   else {print} }}  $TMP_DIR/defs_mod2.h > $TMP_DIR/defs_mod1.h
exec awk -v var=$ACC_TYPE               {{if ($0 ~ /define/&&/ACC_TYPE/  && $0 !~ /!|=|:/) {NF--; print $0 "   " var}   else {print} }}  $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h
exec awk -v var=$INT_PREC               {{if ($0 ~ /define/&&/INT_PREC/  && $0 !~ /!|=/)   {NF--; print $0 "  " var}    else {print} }}  $TMP_DIR/defs_mod2.h > $TMP_DIR/defs_mod1.h
exec awk -v var=$FILE_PATH              {{if ($0 ~ /define/&&/FILE_PATH/ && $0 !~ /!|=/)   {NF--; print $0 " " var}     else {print} }}  $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h






#exec cp $TMP_DIR/defs_mod2.h $WORK_DIR/$SRC_DIR/defs.h
exec cp $TMP_DIR/defs_mod2.h $SRC_DIR_/defs.h
#exec cp $WORK_DIR/$SRC_DIR/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
exec awk                                {{if ($0 ~ /define/&&/[//]/)  {sub(/\/\//, "\n//", $0); print $0} else {print} }}             $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
#exec cp $TMP_DIR/defs_synthesis_mod1.h $WORK_DIR/$SRC_DIR/defs_synthesis.h
exec cp $TMP_DIR/defs_synthesis_mod1.h $SRC_DIR_/defs_synthesis.h

for {set act 0} {$act < $NUM_ITER_1} {incr act} {
          
  set MAX_INPUT_ACTIVATIONS [lindex $MAX_INPUT_ACTIVATIONS_LIST $act]

  #if {$MAX_INPUT_ACTIVATIONS == $START_IN && $START_CNT == 0} {
  #  set START_CNT 1
  #  puts "START_CNT=${START_CNT}"
  #  puts "MAX_INPUT_ACTIVATIONS match!"
  #} elseif {$START_CNT != 4} {
  #  puts "Skip MAX_INPUT_ACTIVATIONS=${MAX_INPUT_ACTIVATIONS}"
  #  continue
  #}
  #define TYPE_IN_ACT                   uint9  // ceil(log2(MAX_INPUT_ACTIVATIONS)) + 1 (to be safe)
  set TYPE_IN_ACT_BITWIDTH [expr {int(ceil(log10($MAX_INPUT_ACTIVATIONS) / 0.301030) + 1)}]
  set TYPE_IN_ACT uint$TYPE_IN_ACT_BITWIDTH

  #exec cp $WORK_DIR/$SRC_DIR/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
  exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
  exec awk -v var=$MAX_INPUT_ACTIVATIONS  {{if ($0 ~ /define/&&/MAX_INPUT_ACTIVATIONS/  && $0 !~ /log2|ONE/)   {NF--; print $0 "         " var}           else {print} }}  $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
  exec awk -v var=$TYPE_IN_ACT            {{if ($0 ~ /define/&&/TYPE_IN_ACT/            && $0 !~ /TYPE_FOR_C/) {NF--; print $0 "                   " var} else {print} }}  $TMP_DIR/defs_synthesis_mod1.h > $TMP_DIR/defs_synthesis_mod2.h
  #exec cp $TMP_DIR/defs_synthesis_mod2.h $WORK_DIR/$SRC_DIR/defs_synthesis.h
  exec cp $TMP_DIR/defs_synthesis_mod2.h $SRC_DIR_/defs_synthesis.h

  for {set outneu 0} {$outneu < $NUM_ITER_2} {incr outneu} {

    set MAX_OUTPUT_NEURONS [lindex $MAX_OUTPUT_NEURONS_LIST $outneu]
    
    #if {$MAX_OUTPUT_NEURONS == $START_OUT && $START_CNT == 1} {
    #  set START_CNT 2
    #  puts "START_CNT=${START_CNT}"
    #  puts "MAX_OUTPUT_NEURONS match!"
    #} elseif {$START_CNT != 4} {
    #  puts "Skip MAX_OUTPUT_NEURONS=${MAX_OUTPUT_NEURONS}"
    #  continue
    #}
    #define TYPE_NEW_OUT_LENGTH           uint4               // ceil(log2(MAX_OUTPUT_NEURONS)) + 1 (to be safe)
    set TYPE_NEW_OUT_LENGTH_BITWIDTH [expr {int(ceil(log10($MAX_OUTPUT_NEURONS) / 0.301030) + 1)}]
    set TYPE_NEW_OUT_LENGTH uint$TYPE_NEW_OUT_LENGTH_BITWIDTH

    #exec cp $WORK_DIR/$SRC_DIR/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
    exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
    exec awk -v var=$MAX_OUTPUT_NEURONS   {{if ($0 ~ /define/&&/MAX_OUTPUT_NEURONS/   && $0 !~ /log2|ONE/)   {NF--; print $0 "            " var} else {print} }}  $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
    exec awk -v var=$TYPE_NEW_OUT_LENGTH  {{if ($0 ~ /define/&&/TYPE_NEW_OUT_LENGTH/  && $0 !~ /TYPE_FOR_K/) {NF--; print $0 "           " var}  else {print} }}  $TMP_DIR/defs_synthesis_mod1.h > $TMP_DIR/defs_synthesis_mod2.h
    #exec cp $TMP_DIR/defs_synthesis_mod2.h $WORK_DIR/$SRC_DIR/defs_synthesis.h
    exec cp $TMP_DIR/defs_synthesis_mod2.h $SRC_DIR_/defs_synthesis.h


    for {set mul 0} {$mul < $NUM_ITER_0} {incr mul} {

      set MUL_NAME [lindex $MUL_LIST $mul]

      #if {$MUL_NAME == $START_MUL && $START_CNT == 2} {
      #  set START_CNT 3
      #  puts "START_CNT=${START_CNT}"
      #  puts "MUL_NAME match!"
      #} elseif {$START_CNT != 4} {
      #  puts "Skip MUL_NAME=${MUL_NAME}"
      #  continue
      #}

      if {$MUL_NAME != "hls"} {
        #exec cp $WORK_DIR/$SRC_DIR/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
        exec cp $SRC_DIR_/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
        exec awk -v var=#pragma\ map_to_operator\ "multiplier_${MUL_NAME}_noioreg"      {{if ($0 ~ /#pragma/&&/map_to_operator/)      {NF=0; print $0 var}                else {print} }}  $TMP_DIR/${CXX_NAME}_orig.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
        exec awk -v var=void\ multiplier_${MUL_NAME}_noioreg\(uint3\ CTRL,              {{if ($0 ~ /void/&&/CTRL/)                    {NF=0; print $0 var}                else {print} }}  $TMP_DIR/${CXX_NAME}_mod1.cpp > $TMP_DIR/${CXX_NAME}_mod2.cpp
        exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG1,\ a1,\ b1,\ product1)\;  {{if ($0 ~ /CONFIG1/&&/a1/&&/b1/&&/product1/) {NF=0; print $0 "            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_mod2.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
        exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG1,\ a2,\ b2,\ product2)\;  {{if ($0 ~ /CONFIG1/&&/a2/&&/b2/&&/product2/) {NF=0; print $0 "            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_mod1.cpp > $TMP_DIR/${CXX_NAME}_mod2.cpp
        #exec cp $TMP_DIR/${CXX_NAME}_mod2.cpp $WORK_DIR/$SRC_DIR/${CXX_NAME}.cpp
        exec cp $TMP_DIR/${CXX_NAME}_mod2.cpp $SRC_DIR_/${CXX_NAME}.cpp
      } elseif {$MUL_NAME == "hls"} {
        #exec cp $WORK_DIR/$SRC_DIR/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
        exec cp $SRC_DIR_/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
        exec awk -v var=//#pragma\ map_to_operator\ "multiplier_${MUL_NAME}_noioreg"    {{if ($0 ~ /#pragma/&&/map_to_operator/)      {NF=0; print $0 var}                else {print} }}  $TMP_DIR/${CXX_NAME}_orig.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
        exec awk -v var=void\ multiplier_${MUL_NAME}_noioreg\(uint3\ CTRL,              {{if ($0 ~ /void/&&/CTRL/)                    {NF=0; print $0 var}                else {print} }}  $TMP_DIR/${CXX_NAME}_mod1.cpp > $TMP_DIR/${CXX_NAME}_mod2.cpp
        exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG1,\ a1,\ b1,\ product1)\;  {{if ($0 ~ /CONFIG1/&&/a1/&&/b1/&&/product1/) {NF=0; print $0 "            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_mod2.cpp > $TMP_DIR/${CXX_NAME}_mod1.cpp
        exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG1,\ a2,\ b2,\ product2)\;  {{if ($0 ~ /CONFIG1/&&/a2/&&/b2/&&/product2/) {NF=0; print $0 "            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_mod1.cpp > $TMP_DIR/${CXX_NAME}_mod2.cpp
        #exec cp $TMP_DIR/${CXX_NAME}_mod2.cpp $WORK_DIR/$SRC_DIR/${CXX_NAME}.cpp
        exec cp $TMP_DIR/${CXX_NAME}_mod1.cpp $SRC_DIR_/${CXX_NAME}.cpp
      }

      set KEYWORD pipehw

      set SRC_DIR $SRC_DIR_

      for {set freqa 0} {$freqa < $NUM_ITER_4} {incr freqa} {

        #set FREQ [lindex $FREQ_LIST $freq]
        #set FREQ [expr {$FREQ*2}]
    
        #if {$FREQ == $START_FREQ && $START_CNT == 3} {
        #  set START_CNT 4
        #  puts "START_CNT=${START_CNT}"
        #  puts "FREQ match!"
        #  puts "--> Synthesizing recovered solution, then continue with the remaining as usual"
        #} elseif {$START_CNT != 4} {
        #  puts "Skip FREQ=${FREQ}"
        #  continue
        #}
        
        #set SOL_DIR $CATAPULT_OUTPUT_DIR
        #set RTL_DIR ${CXX_NAME}_${MUL_NAME}_inact${MAX_INPUT_ACTIVATIONS}_outneu${MAX_OUTPUT_NEURONS}_${KEYWORD}_DIV${DIV}_F${FREQ}
        #set REPORT_FN ${CATAPULT_OUTPUT_DIR}/report_${CXX_NAME}_${MUL_NAME}_inact${MAX_INPUT_ACTIVATIONS}_outneu${MAX_OUTPUT_NEURONS}_${KEYWORD}_DIV${DIV}_F${FREQ}.txt

        #set SOL_NAME Catapult_${CXX_NAME}_${MUL_NAME}_inact${MAX_INPUT_ACTIVATIONS}_outneu${MAX_OUTPUT_NEURONS}_${KEYWORD}_DIV${DIV}_F${FREQ}

        set SOL_DIR solution
        set RTL_DIR rtl_dir
        set REPORT_FN report.txt
        set SOL_NAME sol_name

        exec rm -rf $SOL_DIR/$SOL_NAME
        project new -directory $SOL_DIR/$SOL_NAME

        options set Architectural/DefaultMemMapThreshold 4

        # HIERARCHY
        solution file add $SRC_DIR/defs.h           ;#-exclude true
        solution file add $SRC_DIR/defs_synthesis.h ;#-exclude true
        solution file add $SRC_DIR/tb_top_v2c.cpp   ;#-exclude true
        solution file add $SRC_DIR/$CXX_NAME.cpp
        #solution file add $SRC_DIR/$CXX_NAME_2.cpp -exclude true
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

        #look-here IO delay
        directive set /$CXX_NAME -EFFORT_LEVEL high
        directive set /$CXX_NAME -INPUT_DELAY [expr {double(1000)/$FREQ*0.1} ]
        directive set /$CXX_NAME -OUTPUT_DELAY [expr {double(1000)/$FREQ*0.1} ]


        # ARCHITETURE
        directive set /$CXX_NAME/A1_HH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A1_HL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A1_LH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A1_LL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A2_HH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A2_HL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A2_LH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/A2_LL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W1_HH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W1_HL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W1_LH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W1_LL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W2_HH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W2_HL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W2_LH:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/W2_LL:rsc   -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/OUT:rsc     -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        directive set /$CXX_NAME/OUTBUFF:rsc -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
        # directive set /$CXX_NAME/OUT:rsc     -MAP_TO_MODULE mgc_ioport.mgc_inout_stdreg_en
        # directive set /$CXX_NAME/OUTBUFF:rsc -MAP_TO_MODULE mgc_ioport.mgc_inout_stdreg_en

        directive set /$CXX_NAME/A1_HH   -WORD_WIDTH 4
        directive set /$CXX_NAME/A1_HL   -WORD_WIDTH 4
        directive set /$CXX_NAME/A1_LH   -WORD_WIDTH 4
        directive set /$CXX_NAME/A1_LL   -WORD_WIDTH 4
        directive set /$CXX_NAME/A2_HH   -WORD_WIDTH 4
        directive set /$CXX_NAME/A2_HL   -WORD_WIDTH 4
        directive set /$CXX_NAME/A2_LH   -WORD_WIDTH 4
        directive set /$CXX_NAME/A2_LL   -WORD_WIDTH 4
        directive set /$CXX_NAME/W1_HH   -WORD_WIDTH 4
        directive set /$CXX_NAME/W1_HL   -WORD_WIDTH 4
        directive set /$CXX_NAME/W1_LH   -WORD_WIDTH 4
        directive set /$CXX_NAME/W1_LL   -WORD_WIDTH 4
        directive set /$CXX_NAME/W2_HH   -WORD_WIDTH 4
        directive set /$CXX_NAME/W2_HL   -WORD_WIDTH 4
        directive set /$CXX_NAME/W2_LH   -WORD_WIDTH 4
        directive set /$CXX_NAME/W2_LL   -WORD_WIDTH 4
        directive set /$CXX_NAME/OUT     -WORD_WIDTH $OUT_BITWIDTH_16x
        directive set /$CXX_NAME/OUTBUFF -WORD_WIDTH $OUTBUFF_BITWIDTH

        directive set /$CXX_NAME/core -DESIGN_GOAL $CATAPULT_GOAL

        set loop_dict [dict create]

        # dict of nested loops and unrolling/interleave factor
        dict set loop_dict new_out_length_for 1
        dict set loop_dict init_for $lp_init
        dict set loop_dict c_for $lp_c
        dict set loop_dict k_for $lp_k
        dict set loop_dict wb_for $lp_wb
        dict set loop_dict q_for $lp_q

        dict for {chiave valore} $loop_dict {
          puts "Chiave: $chiave, Valore: $valore"
        }

        # for iterating dict key and values
        dict for {key value} $loop_dict {
          set z $value
          if { $z == 4 } {
            # z was the initiation interval number : ex 1 -> 1
            directive set /$CXX_NAME/core/$key -PIPELINE_INIT_INTERVAL 0
            puts "directive set /$CXX_NAME/core/$key -PIPELINE_INIT_INTERVAL 0"
          } elseif { $z == 3 } {
            directive set /$CXX_NAME/core/$key -PIPELINE_INIT_INTERVAL 2
            puts "directive set /$CXX_NAME/core/$key -PIPELINE_INIT_INTERVAL 2"
          } elseif { $z == 2 } {
            directive set /$CXX_NAME/core/$key -PIPELINE_INIT_INTERVAL 1
            puts "directive set /$CXX_NAME/core/$key -PIPELINE_INIT_INTERVAL 1"
          } elseif { $z == 1 } {
            set zz [ expr $MAX_OUTPUT_NEURONS/2 ]
            directive set /$CXX_NAME/core/$key -UNROLL $zz
            puts "directive set /$CXX_NAME/core/$key -UNROLL $zz"
          } elseif { $z == 0  } {
            directive set /$CXX_NAME/core/$key -UNROLL yes
            puts "directive set /$CXX_NAME/core/$key -UNROLL yes"
          }
        }; # dict for loop for unrolling purposes

        # setting interleave for k_for
        set memory_interleave_weight 1
        if { $lp_k == 1 } {
          set memory_interleave_weight [ expr $MAX_OUTPUT_NEURONS/2 ]
        } elseif { $lp_k == 0 } {
          set memory_interleave_weight $MAX_OUTPUT_NEURONS
        }

        directive set /$CXX_NAME/W1_HH:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W1_HL:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W1_LH:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W1_LL:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W2_HH:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W2_HL:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W2_LH:rsc -INTERLEAVE $memory_interleave_weight
        directive set /$CXX_NAME/W2_LL:rsc -INTERLEAVE $memory_interleave_weight

        

        # CAMBIARE
        # directive set /$CXX_NAME/core/new_out_length_for  -PIPELINE_INIT_INTERVAL 1
        
        # CAMBIARE
        #if {$MAX_INPUT_ACTIVATIONS > 1} {
        #  #directive set /$CXX_NAME/core/c_for             -PIPELINE_INIT_INTERVAL 1
        #}



        # CAMBIARE
        if {$MAX_OUTPUT_NEURONS > 1} {
          directive set /$CXX_NAME/core/final_output:rsc          -MAP_TO_MODULE {[Register]}
          directive set /$CXX_NAME/core/output_acc:rsc            -MAP_TO_MODULE {[Register]}
          # directive set /$CXX_NAME/core/outputq_quantized_4x:rsc  -MAP_TO_MODULE {[Register]}
          # directive set /$CXX_NAME/core/outputq_quantized_8x:rsc  -MAP_TO_MODULE {[Register]}
          # directive set /$CXX_NAME/core/outputq_quantized_16x:rsc -MAP_TO_MODULE {[Register]}
 
          # directive set /$CXX_NAME/core/k_for            -UNROLL yes
 
          # directive set /$CXX_NAME/core/init_for         -PIPELINE_INIT_INTERVAL 1
          # directive set /$CXX_NAME/core/wb_for           -PIPELINE_INIT_INTERVAL 1
          # directive set /$CXX_NAME/core/q_for            -PIPELINE_INIT_INTERVAL 1

        }

        directive set /$CXX_NAME/IN_ACTIVATIONS:rsc                -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/RST_OUT_ACC:rsc                   -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/EN_QUANTIZATION:rsc               -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/CONFIG1:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/CONFIG2:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/EN_RELU:rsc                       -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/OUTPUT_LENGTH:rsc                 -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/WEIGHTS_CROSSPRODUCT:rsc          -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/SCALING_FACTOR_INPUTS_WEIGHTS:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/BIASQ_SCALED:rsc                  -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/SCALING_FACTOR_OUT_INVERSE:rsc    -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
        directive set /$CXX_NAME/Z_O2:rsc                          -MAP_TO_MODULE ccs_ioport.ccs_in_rdy

        go architect

        project save

        # RESOURCES
        # CAMBIARE
        set W_CROSS_BITWIDTH_mod          [expr $W_CROSS_BITWIDTH          * $MAX_OUTPUT_NEURONS]
        set SF_IN_W_TOT_BITWIDTH_mod      [expr $SF_IN_W_TOT_BITWIDTH      * $MAX_OUTPUT_NEURONS]
        set BIASQ_SCALED_TOT_BITWIDTH_mod [expr $BIASQ_SCALED_TOT_BITWIDTH * $MAX_OUTPUT_NEURONS]
          
        if { ($MUL_NAME != "hls") && ($CXX_NAME != "fcmei_v3_standard") } {
          # CAMBIARE
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(13,$TYPE_IN_ACT_BITWIDTH)          -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(24,1) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(25,1) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(26,3) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(27,2) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(28,1) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(29,$TYPE_NEW_OUT_LENGTH_BITWIDTH)  -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(30,$W_CROSS_BITWIDTH_mod)          -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(31,$SF_IN_W_TOT_BITWIDTH_mod)      -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(32,$BIASQ_SCALED_TOT_BITWIDTH_mod) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(33,$SF_OUT_INV_TOT_BITWIDTH)       -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(34,$Z_BITWIDTH)                    -REGISTER_INPUT true

        } else {
          #elseif { ($MUL_NAME == "hls") && ($CXX_NAME == "fcmei_v3_standard") } {  
          # CAMBIARE
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(9,$TYPE_IN_ACT_BITWIDTH)           -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(20,1) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(21,1) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(22,3) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(23,2) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(24,1) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(25,$TYPE_NEW_OUT_LENGTH_BITWIDTH)  -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(26,$W_CROSS_BITWIDTH_mod)          -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(27,$SF_IN_W_TOT_BITWIDTH_mod)      -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(28,$BIASQ_SCALED_TOT_BITWIDTH_mod) -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(29,$SF_OUT_INV_TOT_BITWIDTH)       -REGISTER_INPUT true
          directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(30,$Z_BITWIDTH)                    -REGISTER_INPUT true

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

        #chiamata .py per generazione di stimoli
        #copia in cartella locale

        puts "en_quant_tb_0"
        set EN_QUANTIZATION_TB 0
        exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
        exec awk -v var=$EN_QUANTIZATION_TB  {{if ($0 ~ /define/&&/EN_QUANTIZATION_TB/ )    {NF--; print $0 "            " var}     else {print} }}  $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
        exec cp $TMP_DIR/defs_synthesis_mod1.h $SRC_DIR_/defs_synthesis.h

        flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim clean
        flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim sim

        puts "en_quant_tb_1"
        set EN_QUANTIZATION_TB 1
        exec cp $SRC_DIR_/defs_synthesis.h $TMP_DIR/defs_synthesis_orig.h
        exec awk -v var=$EN_QUANTIZATION_TB  {{if ($0 ~ /define/&&/EN_QUANTIZATION_TB/ )    {NF--; print $0 "            " var}     else {print} }}  $TMP_DIR/defs_synthesis_orig.h > $TMP_DIR/defs_synthesis_mod1.h
        exec cp $TMP_DIR/defs_synthesis_mod1.h $SRC_DIR_/defs_synthesis.h

        flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim clean
        flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim sim
        puts "en_quant_tb_end"

        #verificare, che nel catapult.log ci siano 2 valori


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

        #file mkdir $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/
        # LUT
        #exec cp -rf $SOL_DIR/$SOL_NAME/td_ccore_solutions $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/
        #file copy -force $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/rtl.vhdl $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/rtl_${RTL_DIR}.vhdl

        if {$CSIM == "1"} {
          flow run /SCVerify/launch_make ./scverify/Verify_orig_cxx_osci.mk {} SIMTOOL=osci sim
        } elseif {$RTLSIM == "1"} {
          flow package option set /SCVerify/TB_STACKSIZE 64000000000
          flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim simgui
        }

        #project report -filename $REPORT_FN -area 1 -bom 1 -clock 1 -loops 1 -memories 1 -registers 1 -summary 1 -timing 1
        project report -filename $REPORT_FN -all
  
        

        # Remove some files to save disk space
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/schematic.nlv
        ##exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/concat*
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.v
        ##exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.v_*
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.dc
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.sdc
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/CDesignChecker
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.rpt
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.tcl
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.mk
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.txt
        #exec rm -rf $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/*.vhdl

        project close
      
  };  # for freq loop
}; # for mult loop
}; # for set outneu
}; # for num_iter

exec rm -rf $TMP_DIR
exec rm -rf tmp*

#to the end
set time_end [clock  seconds]
set time_elapsed [ expr {$time_end - $time_start}]
set file1 [open "time_report.tcl.rep" w]
puts $file1 $time_start
puts $file1 $time_end
puts $file1 $formatted_time
close $file1

exec touch catapult_report.check

puts "quit"

#quit