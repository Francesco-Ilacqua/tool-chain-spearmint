import os
from multiprocessing import Pool
def Csim(i):
	os.system("./csim_scripts/run_HLS_csim%d.tcl" % i)

with Pool(4) as p:
	p.map(Csim,[1,2,3,4])
