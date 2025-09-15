# Open a Terminal in ~/dse_thesis/hls_syn folder. Then lunch:
# source /home/phd-students/luca.urbinati/scripts/env_variables_eda_tools.sh
# catapult -shell -f <neme_of_this_script>.tcl

# This script will: launch Catapult HLS many times to synthesize 
# the C/C++ code provided in CXX_NAME with different hardware knobs,
# such as input/output channels and directives (unrolling, pipelining, ...);
# save each generated RTL file in the SYNOPSYS_OUTPUT_DIR
# to be ready for the following logic synthesis with Synopsys Design Compiler.

set WORK_DIR [ file dirname [ file normalize [ info script ] ] ]

# CAMBIARE
set SRC_DIR src_conv2d_m4_v7

set CATAPULT_OUTPUT_DIR ./catapult_syn_final
exec mkdir -p $CATAPULT_OUTPUT_DIR
set SYNOPSYS_OUTPUT_DIR ../logic_syn/src
exec mkdir -p $SYNOPSYS_OUTPUT_DIR
set MUL_LIB_NAME st_multipliers_lib_ccore

# CAMBIARE
set CXX_NAME conv2d_m4_v7_reconf
set CXX_NAME_2 conv2d_m4_v7_standard

# CAMBIARE
#set MUL_LIST  {gautschi casu hlsccoremanual mei hls}
set MUL_LIST  {gautschi}
#set NUM_ITER_0 [llength $MUL_LIST]
set NUM_ITER_0 1

# CAMBIARE
set CATAPULT_GOAL Latency
#set CATAPULT_GOAL Area

# CAMBIARE
#set FREQ_LIST {100 200 300 400 500 600 700 800 900 1000}
set FREQ 600
set TCLK 1.6667
#set CLK_HIGH_TIME_LIST {5 2.5 1.665 1.25 1 0.835 0.715 0.625 0.555 0.5}
set CLK_HIGH_TIME 0.835

# CAMBIARE
#set NUM_FREQ [llength $FREQ_LIST]
set MAX_IN_CH_LIST  {4 8 16 32}
set NUM_ITER_1 [llength $MAX_IN_CH_LIST]
set NUM_ITER_1 1
set MAX_OUT_CH_LIST {4 8 16 32}
set NUM_ITER_2 [llength $MAX_OUT_CH_LIST]
set NUM_ITER_2 1

set ACC_BITWIDTH_LIST {40 41 42 43}

# CAMBIARE
set CSIM 0
set RTLSIM 0
set DEBUG 0

set TMP_DIR $WORK_DIR/tmp_dir_conv2d
exec mkdir -p $TMP_DIR
exec rm -rf $TMP_DIR/*


for {set mul 0} {$mul < $NUM_ITER_0} {incr mul} {

  set MUL_NAME [lindex $MUL_LIST $mul]

  if {$MUL_NAME != "hls"} {
    exec cp $WORK_DIR/$SRC_DIR/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
    exec awk -v var=#pragma\ map_to_operator\ "multiplier_${MUL_NAME}_noioreg"  {{if ($0 ~ /#pragma/&&/map_to_operator/)   {NF=0; print $0 var} else {print} }}                                 $TMP_DIR/${CXX_NAME}_orig.cpp >  $TMP_DIR/${CXX_NAME}_orig2.cpp
    exec awk -v var=void\ multiplier_${MUL_NAME}_noioreg\(uint3\ CTRL,          {{if ($0 ~ /void/&&/CTRL/)                 {NF=0; print $0 var} else {print} }}                                 $TMP_DIR/${CXX_NAME}_orig2.cpp > $TMP_DIR/${CXX_NAME}_orig.cpp
    exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG,\ a,\ b,\ product)\;  {{if ($0 ~ /CONFIG/&&/a/&&/b/&&/product/)  {NF=0; print $0 "                            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_orig.cpp >  $TMP_DIR/${CXX_NAME}_orig2.cpp
    exec cp $TMP_DIR/${CXX_NAME}_orig2.cpp $WORK_DIR/$SRC_DIR/${CXX_NAME}.cpp
  } elseif {$MUL_NAME == "hls"} {
    exec cp $WORK_DIR/$SRC_DIR/$CXX_NAME.cpp $TMP_DIR/${CXX_NAME}_orig.cpp
    exec awk -v var=//#pragma\ map_to_operator\ "multiplier_${MUL_NAME}_noioreg"  {{if ($0 ~ /#pragma/&&/map_to_operator/)   {NF=0; print $0 var} else {print} }}                                 $TMP_DIR/${CXX_NAME}_orig.cpp >  $TMP_DIR/${CXX_NAME}_orig2.cpp
    exec awk -v var=void\ multiplier_${MUL_NAME}_noioreg\(uint3\ CTRL,            {{if ($0 ~ /void/&&/CTRL/)                 {NF=0; print $0 var} else {print} }}                                 $TMP_DIR/${CXX_NAME}_orig2.cpp > $TMP_DIR/${CXX_NAME}_orig.cpp
    exec awk -v var=multiplier_${MUL_NAME}_noioreg(CONFIG,\ a,\ b,\ product)\;    {{if ($0 ~ /CONFIG/&&/a/&&/b/&&/product/)  {NF=0; print $0 "                            " var} else {print} }}  $TMP_DIR/${CXX_NAME}_orig.cpp >  $TMP_DIR/${CXX_NAME}_orig2.cpp
    exec cp $TMP_DIR/${CXX_NAME}_orig2.cpp $WORK_DIR/$SRC_DIR/${CXX_NAME}.cpp
  }

  for {set mci 0} {$mci < $NUM_ITER_1} {incr mci} {
      
    set MAX_IN_CH [lindex $MAX_IN_CH_LIST $mci]
    set ACC_BITWIDTH [lindex $ACC_BITWIDTH_LIST $mci]

    for {set moc 0} {$moc < $NUM_ITER_2} {incr moc} {
    
      set MAX_OUT_CH [lindex $MAX_OUT_CH_LIST $moc]

      #set FREQ [lindex $FREQ_LIST $f]
      #set TCLK [expr {1000/$FREQ}]
      #set CLK_HIGH_TIME [lindex $CLK_HIGH_TIME_LIST $f]
      set MAX_OUT_CH [lindex $MAX_OUT_CH_LIST $moc]

      exec cp $WORK_DIR/$SRC_DIR/defs.h $TMP_DIR/defs_orig.h
      exec awk {{if ($0 ~ /define/&&/[/]/ && $0 !~ /--/) {sub(/[/]/, "\n/", $0); print $0} else {print} }} $TMP_DIR/defs_orig.h > $TMP_DIR/defs_mod1.h
      exec awk -v var=$DEBUG        {{if ($0 ~ /define/&&/DEBUG/                  && $0 !~ /!|=/)           {NF--; print $0 " " var} else {print} }}            $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h
      exec awk -v var=$MAX_IN_CH    {{if ($0 ~ /define/&&/MAX_INPUT_CHANNELS/     && $0 !~ /SIZE|BITWIDTH/) {NF--; print $0 "     " var} else {print} }}        $TMP_DIR/defs_mod2.h > $TMP_DIR/defs_mod1.h
      exec awk -v var=$MAX_OUT_CH   {{if ($0 ~ /define/&&/MAX_OUTPUT_CHANNELS/    && $0 !~ /SIZE/)          {NF--; print $0 "    " var} else {print} }}         $TMP_DIR/defs_mod1.h > $TMP_DIR/defs_mod2.h
      exec awk -v var=$ACC_BITWIDTH {{if ($0 ~ /define/&&/ACC_BITWIDTH/)                                    {NF--; print $0 "           " var} else {print} }}  $TMP_DIR/defs_mod2.h > $TMP_DIR/defs_mod1.h
      exec cp $TMP_DIR/defs_mod1.h $WORK_DIR/$SRC_DIR/defs.h

      set SOL_DIR $CATAPULT_OUTPUT_DIR
      set RTL_DIR ${CXX_NAME}_${MUL_NAME}_inch${MAX_IN_CH}_outch${MAX_OUT_CH}
      set REPORT_FN ${CATAPULT_OUTPUT_DIR}/report_${CXX_NAME}_${MUL_NAME}_inch${MAX_IN_CH}_outch${MAX_OUT_CH}.txt

      set SOL_NAME Catapult_${CXX_NAME}_${MUL_NAME}_inch${MAX_IN_CH}_outch${MAX_OUT_CH}

      exec rm -rf $SOL_DIR/$SOL_NAME
      project new -directory $SOL_DIR/$SOL_NAME

      # HIERARCHY
      solution file add $SRC_DIR/defs.h -exclude true
      solution file add $SRC_DIR/tb_top.cpp -exclude true
      solution file add $SRC_DIR/$CXX_NAME.cpp
      solution file add $SRC_DIR/$CXX_NAME_2.cpp -exclude true
      solution design set $CXX_NAME -top
      go compile

      # LIBRARIES
      solution library add ccs_sample_mem -- -rtlsyntool DesignCompiler -vendor STMicroelectronics -technology {CMOS FDSOI 28 nm}
      solution library add C28SOI_SC_12_CORE_LL_dc
      solution library add ccs_ram_sync_quadport
      solution library add $MUL_LIB_NAME
      go libraries

      # MAPPING
      set CLK_FLAG [expr "{clk {-CLOCK_PERIOD $TCLK -CLOCK_EDGE rising -CLOCK_HIGH_TIME $CLK_HIGH_TIME -CLOCK_OFFSET 0.000000 -CLOCK_UNCERTAINTY 0.0 -RESET_KIND sync -RESET_SYNC_NAME rst -RESET_SYNC_ACTIVE high -RESET_ASYNC_NAME arst_n -RESET_ASYNC_ACTIVE low -ENABLE_NAME {} -ENABLE_ACTIVE high}}"]
      directive set -CLOCKS $CLK_FLAG
      go assembly

      # ARCHITETURE
      directive set /$CXX_NAME/INPUT:rsc -MAP_TO_MODULE ccs_ram_sync_quadport.ccs_ram_sync_quadport
      directive set /$CXX_NAME/IN_WIDTH:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/IN_CH:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/WEIGHT:rsc -MAP_TO_MODULE ccs_ram_sync_quadport.ccs_ram_sync_quadport
      directive set /$CXX_NAME/WEIGHT:rsc -INTERLEAVE $MAX_OUT_CH
      directive set /$CXX_NAME/K_SIZE:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/K_STRIDE:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/OUTPUT:rsc -MAP_TO_MODULE ccs_sample_mem.ccs_ram_sync_singleport
      directive set /$CXX_NAME/OUTPUT:rsc -INTERLEAVE $MAX_OUT_CH
      directive set /$CXX_NAME/OUT_WIDTH:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/RST_OUT_ACC:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/CONFIG:rsc -MAP_TO_MODULE ccs_ioport.ccs_in_rdy
      directive set /$CXX_NAME/core -DESIGN_GOAL Latency

      if {$MAX_OUT_CH != 1} {
          directive set /$CXX_NAME/core/co_for -UNROLL yes
          directive set /$CXX_NAME/core/init_for -UNROLL yes
          directive set /$CXX_NAME/core/wb_for -UNROLL yes
      }
      directive set /$CXX_NAME/core/ci_for -PIPELINE_INIT_INTERVAL 1
      directive set /$CXX_NAME/core/i_for -PIPELINE_INIT_INTERVAL 1
      directive set /$CXX_NAME/core/j_for -PIPELINE_INIT_INTERVAL 1

      directive set /$CXX_NAME/core/h_for:output_acc:rsc -MAP_TO_MODULE {[Register]}

      go architect

      # RESOURCES
      if {$MUL_NAME != "hls"} {
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(6,5) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(7,6) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(9,3) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(10,1) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(12,5) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(13,1) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(14,3) -REGISTER_INPUT true
      } elseif {$MUL_NAME == "hls"} {  
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(2,5) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(3,6) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(10,3) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(6,1) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(8,5) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(9,1) -REGISTER_INPUT true
        directive set /$CXX_NAME/core/ccs_ioport.ccs_in_rdy(5,3) -REGISTER_INPUT true
      }

      # SCHEDULE
      go allocate

      # RTL
      go extract

      project save

      file mkdir $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/
      # LUT
      #exec cp -rf $SOL_DIR/$SOL_NAME/td_ccore_solutions $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/
      file copy -force $SOL_DIR/$SOL_NAME/$CXX_NAME.v1/rtl.vhdl $SYNOPSYS_OUTPUT_DIR/$RTL_DIR/rtl_${RTL_DIR}.vhdl

      if {$CSIM == "1"} {
        flow run /SCVerify/launch_make ./scverify/Verify_orig_cxx_osci.mk {} SIMTOOL=osci sim
      } elseif {$RTLSIM == "1"} {
        flow package option set /SCVerify/TB_STACKSIZE 64000000000
        flow run /SCVerify/launch_make ./scverify/Verify_rtl_vhdl_msim.mk {} SIMTOOL=msim simgui
      }

      #project report -filename $REPORT_FN -area 1 -bom 1 -clock 1 -loops 1 -memories 1 -registers 1 -summary 1 -timing 1
      project report -filename $REPORT_FN -all
      # Look at "post-assignment area" to see the same value of Catapult's Table
      project close

    }

  }

}

exec rm -rf $TMP_DIR

quit
