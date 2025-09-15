set netlist ../netlist/netlist.v
set file_saif ../saif/myiir_syn.saif
set instance tb_fir/UUT
set clock_name CLK
set output_p output_power

read_verilog -netlist $netlist

current_design iir_filter

read_saif -input $file_saif -instance $instance -unit ns -scale 1

create_clock -name MY_CLK -period 10.0 $clock_name

file mkdir $output_p

report_power > $output_p/power_report.rep
