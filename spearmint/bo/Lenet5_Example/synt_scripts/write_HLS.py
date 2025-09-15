import define_lines


def clean_file(dir):
    f = open(dir, "w+")
    f.write("")
    f.close()


def write_line(dir, l):
    f = open(dir, "a")
    f.write(l)
    f.close()


def write_from_template(dir, template):
    f1 = open(template, "r")
    f2 = open(dir, "a")
    lines = f1.readlines()
    f2.writelines(lines)
    f2.close()
    f1.close()


##### Write to define.h ######
hlspath = "../hls_src/"
dirpath = hlspath + "define.h"
clean_file(dirpath)
template = hlspath + "template1.h"
write_from_template(dirpath, template)
for i in range(len(define_lines.lines)):
    write_line(dirpath, define_lines.lines[i])
template = hlspath + "template2.h"
write_from_template(dirpath, template)

##### Write to csim_scrip.tcl #######
# clean_file("csim_script.tcl")
# write_from_template("csim_script.tcl","script_template.tcl")
# for i in range(len(define_lines.script_lines_csim)):
#        write_line("csim_script.tcl",define_lines.script_lines_csim[i])

##### Write to synt_script.tcl #####
syntpath = "./"
synt_script = syntpath + "synt_script.tcl"
synt_template = syntpath + "synt_script_template.tcl"
clean_file(synt_script)
write_from_template(synt_script, synt_template)
for i in range(len(define_lines.script_lines_synt)):
    write_line(synt_script, define_lines.script_lines_synt[i])
