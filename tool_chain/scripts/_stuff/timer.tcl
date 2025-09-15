#!/usr/bin/env tclsh

set timeout_seconds 10  ;
set script_running 1    ;
proc my_script {} {
    puts "Executing the script..." }
after [expr {$timeout_seconds * 60 *1000}] {
    if {$script_running} {
        puts "Script timed out!"
        exit ; } }
my_script
set script_running 0

