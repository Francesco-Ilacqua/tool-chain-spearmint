import numpy as np
import sys
sys.path.append("/home/amir2/miniconda2/lib/python2.7/site-packages/")
import pandas as pd
import matplotlib.pyplot as plt
import math
from paretoset import paretoset
dirp = sys.argv[1]##"/home/amir2/Documents/Spearmint-master/examples/MLP_MNIST/output/"
iterations = int(sys.argv[2])
dirp2 = sys.argv[3]##"/home/amir2/Documents/Spearmint-master/examples/MLP_MNIST/output/"
iterations2 = int(sys.argv[4])

#########  Reading from MOBOC outputs ################
Latency_array = np.zeros(iterations)
LUT_array = np.zeros(iterations)
DSP_array = np.zeros(iterations)
FF_array = np.zeros(iterations)
BRAM_array = np.zeros(iterations)
ClkMeet_array = np.zeros(iterations)
#Train_error_array = np.zeros(iterations)
#Test_error_array = np.zeros(iterations)
Hw_error_array = np.zeros(iterations)
Interval_array = np.zeros(iterations)
error_meet_array = np.zeros(iterations)

Hw_error_array_linear = np.zeros(iterations2)
#############################################################################
strLat = ", \'Latency\': "
lenLat = len(strLat)
strLUT = ", \'LUT\': "
lenLUT = len(strLUT)
strDSP = "{\'DSP\': "
lenDSP = len(strDSP)
strFF = ", \'FF\': "
lenFF = len(strFF)
strBRAM = ", \'BRAM\': "
lenBRAM = len(strBRAM)
strClkMeet = ", \'clk_meet\': "
lenClkMeet = len(strClkMeet)
strHwError = ", \'Hw_error\': "
lenHwError = len(strHwError)
strInterval = ", \'Interval\': "
lenInterval = len(strInterval)
strErrMeet = ", \'error_meet\': "
lenErrMeet = len(strErrMeet)
endofline = "}"
lenEnd = len(endofline)
#############################################################################
for i in range(1,iterations+1):
	if i<10:
		dirpath = dirp + "0000000{:d}.out"
	elif i<100:
		dirpath = dirp + "000000{:d}.out"		
	else:
		dirpath = dirp + "00000{:d}.out"
	dirpathNew = dirpath.format(i)
	
	with open(dirpathNew,'r') as f:
		oneBeforeLast = None
		last = None
		for line in f:
			oneBeforeLast = last
			last = line
	f.close()	
	

	pLatency = oneBeforeLast.find(strLat)
	pLUT = oneBeforeLast.find(strLUT)
	pDSP = oneBeforeLast.find(strDSP)
	pFF = oneBeforeLast.find(strFF)
	pClkMeet = oneBeforeLast.find(strClkMeet)
	pHw_error = oneBeforeLast.find(strHwError)## Hw error
	pInterval = oneBeforeLast.find(strInterval)##
	pBRAM = oneBeforeLast.find(strBRAM)
	pErrMeet = oneBeforeLast.find(strErrMeet)
	endline = oneBeforeLast.find(endofline)
	
	DSP = oneBeforeLast[pDSP+lenDSP:pLatency]
	Latency = oneBeforeLast[pLatency+lenLat:pFF]
	FF = oneBeforeLast[pFF+lenFF:pLUT]
	LUT = oneBeforeLast[pLUT+lenLUT:pBRAM]
	BRAM = oneBeforeLast[pBRAM+lenBRAM:pClkMeet]	
	ClkMeet = oneBeforeLast[pClkMeet+lenClkMeet:pHw_error]
	Hw_error = oneBeforeLast[pHw_error+lenHwError:pInterval]
	Interval = oneBeforeLast[pInterval+lenInterval:pErrMeet]
	error_meet = oneBeforeLast[pErrMeet+lenErrMeet:endline]
	
	Latency = float( Latency) 
	LUT = float(LUT)
	DSP = float(DSP)
	FF = float(FF)
	BRAM = float(BRAM)
	ClkMeet = float(ClkMeet)
	error_meet = float(error_meet)
	Hw_error = float(Hw_error)
	Interval = float(Interval)
	
	Latency_array[i-1] = Latency
	LUT_array[i-1] = LUT
	DSP_array[i-1] = DSP
	FF_array[i-1] = FF
	BRAM_array[i-1] = BRAM
	ClkMeet_array[i-1] = ClkMeet
#	Train_error_array[i-1] = Train_error
#	Test_error_array[i-1] = Test_error
	Hw_error_array[i-1] = Hw_error
	Interval_array[i-1] = Interval
	error_meet_array[i-1] =  error_meet

#######################

strLat = ", \'Latency\': "
lenLat = len(strLat)
strLUT = ", \'LUT\': "
lenLUT = len(strLUT)
strDSP = "{\'DSP\': "
lenDSP = len(strDSP)
strFF = ", \'FF\': "
lenFF = len(strFF)
strTimeError = ", \'Time_Error\': "
lenTimeError = len(strTimeError)
strBRAM = ", \'BRAM\': "
lenBRAM = len(strBRAM)
strClkMeet = ", \'clk_meet\': "
lenClkMeet = len(strClkMeet)
strHwError = ", \'Hw_error\': "
lenHwError = len(strHwError)
strInterval = ", \'Interval\': "
lenInterval = len(strInterval)
strErrMeet = ", \'error_meet\': "
lenErrMeet = len(strErrMeet)
endofline = "}"
lenEnd = len(endofline)

for i in range(1,iterations2+1):
	if i<10:
		dirpath = dirp2 + "0000000{:d}.out"
	elif i<100:
		dirpath = dirp2 + "000000{:d}.out"		
	else:
		dirpath = dirp2 + "00000{:d}.out"
	dirpathNew = dirpath.format(i)
	
	with open(dirpathNew,'r') as f:
		oneBeforeLast = None
		last = None
		for line in f:
			oneBeforeLast = last
			last = line
	f.close()	
	

	pHw_error = oneBeforeLast.find(strHwError)## Hw error
	pBRAML = oneBeforeLast.find(strBRAM)
	Hw_errorL = oneBeforeLast[pHw_error+lenHwError:pBRAML]
	Hw_errorL = float(Hw_errorL)
	Hw_error_array_linear[i-1] = Hw_errorL

#######################
neg_brams = [i+1 for i in range(iterations) if BRAM_array[i]<0]
neg_DSP = [i+1 for i in range(iterations) if DSP_array[i]<0]
neg_LUT = [i+1 for i in range(iterations) if LUT_array[i]<0]
neg_FF = [i+1 for i in range(iterations) if FF_array[i]<0]
neg_ClkMeet = [i+1 for i in range(iterations) if ClkMeet_array[i]<0]
neg_errMeet = [i+1 for i in range(iterations) if error_meet_array[i]<0]
##### Total BO iterations #####
iter_BO_total = [i+1 for i in range(iterations)]
iter_BO_total_linear = [i+1 for i in range(iterations2)]
iter_BO_Met = [i for i in iter_BO_total if i not in neg_LUT and i not in neg_brams and i not in neg_DSP and i not in neg_FF and i not in neg_ClkMeet and i not in neg_errMeet]
print(len(iter_BO_Met))
Error_Hw_total = [ (math.log(i+1)) for i in Hw_error_array]
#Error_train_total = [100 * (abs(i)) for i in Train_error_array]
#Error_test_total = [100 * (abs(i)) for i in Test_error_array]
Time_total = [1000. * i /1e9 for i in Latency_array]
Interval_total = [1000. * i /1e9 for i in Interval_array]
Clk_meet_pos = [i for i in ClkMeet_array if i not in neg_ClkMeet]
Time_met = [Time_total[i-1] for i in iter_BO_Met]
Interval_met = [Interval_total[i-1] for i in iter_BO_Met]
####################################################
Error_Hw_Met = [Error_Hw_total[i-1] for i in iter_BO_Met]
#Error_train_Met = [Error_train_total[i-1] for i in iter_BO_Met]
#Error_test_Met = [Error_test_total[i-1] for i in iter_BO_Met]
############################################################################################
#Data = pd.DataFrame({"Error Hw (%)":Error_Hw_Met,"Error Test":Error_test_Met}, index = iter_BO_Met)
#Data.plot(x="Error Hw (%)",y="Error Test",style='o')
#plt.show()

Error_Hw_total_linear = [100 * (abs(i)) for i in Hw_error_array_linear]
###################################################################################################
Data = pd.DataFrame({"Error Hw (%)":Error_Hw_Met,"Time (ms)":Time_met}, index = iter_BO_Met)
Data2_err = Error_Hw_Met[-1-10:-1]
Data2_time = Time_met[-1-10:-1]

Data.plot(x="Error Hw (%)",y="Time (ms)",style='o')
plt.show()
Data.plot.scatter(x="Error Hw (%)",y="Time (ms)",s=2*np.ones(len(iter_BO_Met))*iter_BO_Met)
plt.plot(Data2_err,Data2_time,'ro')
plt.rcParams.update({'font.size':15})
plt.show()
###################################################################################################
Data = pd.DataFrame({"Error Hw total (%)":Error_Hw_total,"Time (ms)":Time_total}, index = iter_BO_total)
Data2_err = Error_Hw_total[-1-10:-1]
Data2_time = Time_total[-1-10:-1]

Data.plot(x="Error Hw total (%)",y="Time (ms)",style='o')
plt.show()
Data.plot.scatter(x="Error Hw total (%)",y="Time (ms)",s=2*np.ones(len(iter_BO_total))*iter_BO_total)
plt.plot(Data2_err,Data2_time,'ro')
plt.rcParams.update({'font.size':15})
plt.show()
###################################################################################################
#Data = pd.DataFrame({"Error Test":Error_test_Met,"Time (ms)":Time_met}, index = iter_BO_Met)
#Data.plot(x="Error Test",y="Time (ms)",style='o')
#plt.show()
####################################################
plt.plot(iter_BO_total, Time_total, 'b-o')
plt.xlabel("BO iterations")
plt.ylabel("Time (ms)")
plt.show()
########################################################################################
#plt.plot(iter_BO_total, Error_test_total, 'b-o')
#plt.xlabel("BO iterations")
#plt.ylabel("Test error (%)")
#plt.show()
########################################################################################
plt.plot(iter_BO_total, Interval_total, 'b-o')
plt.xlabel("BO iterations")
plt.ylabel("Interval (ms)")
plt.show()
#########################################################################################
figg,axx = plt.subplots()
plt.rcParams.update({'font.size':12})
plt.rcParams.update({'font.weight':'bold'})
axx.plot(iter_BO_total, Error_Hw_total, 'b-o',label = 'joint, exp')
axx.tick_params(axis='both', which='major', labelsize=12)
axx.set_xlabel("BO iterations", fontsize = 12, fontweight = 'bold')
axx.set_ylabel("Hw Error2 (%)", fontsize = 12, fontweight = 'bold')
plt.xticks(weight = 'bold')
plt.yticks(weight = 'bold')
plt.legend(loc = 'upper right')
plt.show()
##########################################################################################
figg,axx = plt.subplots()
plt.rcParams.update({'font.size':12})
plt.rcParams.update({'font.weight':'bold'})
axx.plot(iter_BO_total_linear, Error_Hw_total_linear, 'r-o',label = 'joint, linear')
axx.tick_params(axis='both', which='major', labelsize=12)
axx.set_xlabel("BO iterations", fontsize = 12, fontweight = 'bold')
axx.set_ylabel("Hw Error2 (%)", fontsize = 12, fontweight = 'bold')
plt.xticks(weight = 'bold')
plt.yticks(weight = 'bold')
plt.legend(loc = 'upper right')
plt.show()
##########################################################################################
data1 = Error_Hw_total
for i in range(33):
   Error_Hw_total_linear = np.append(Error_Hw_total_linear,None)
data2 = Error_Hw_total_linear
t = iter_BO_total
fig, ax1 = plt.subplots()

color = 'tab:blue'
ax1.set_xlabel('BO iters')
ax1.set_ylabel('exp error', color=color)
ax1.plot(t, data1, color=color,marker = 'o')
ax1.tick_params(axis='y', labelcolor=color)

ax2 = ax1.twinx()  # instantiate a second axes that shares the same x-axis

color = 'tab:pink'
ax2.set_ylabel('linear error', color=color)  # we already handled the x-label with ax1
ax2.plot(t, data2, color=color,marker = 'o')
ax2.tick_params(axis='y', labelcolor=color)

fig.tight_layout()  # otherwise the right y-label is slightly clipped
plt.show()

##########################################################################################

data1 = BRAM_array
data2 = DSP_array
t = iter_BO_total
fig, ax1 = plt.subplots()

color = 'tab:blue'
ax1.set_xlabel('BO iters')
ax1.set_ylabel('Remaining BRAMs', color=color)
ax1.plot(t, data1, color=color,marker = 'o')
ax1.tick_params(axis='y', labelcolor=color)

ax2 = ax1.twinx()  # instantiate a second axes that shares the same x-axis

color = 'tab:red'
ax2.set_ylabel('Remaining DSPs', color=color)  # we already handled the x-label with ax1
ax2.plot(t, data2, color=color,marker = 'o')
ax2.tick_params(axis='y', labelcolor=color)

fig.tight_layout()  # otherwise the right y-label is slightly clipped
plt.show()
########################################################################################
data1 = FF_array
data2 = LUT_array
t = iter_BO_total
fig, ax1 = plt.subplots()

color = 'tab:blue'
ax1.set_xlabel('BO iterations')
ax1.set_ylabel('Remaining FFs', color=color)
ax1.plot(t, data1, color=color,marker = 'o')
ax1.tick_params(axis='y', labelcolor=color)

ax2 = ax1.twinx()  # instantiate a second axes that shares the same x-axis

color = 'tab:red'
ax2.set_ylabel('Remaining LUTs', color=color)  # we already handled the x-label with ax1
ax2.plot(t, data2, color=color,marker = 'o')
ax2.tick_params(axis='y', labelcolor=color)

fig.tight_layout()  # otherwise the right y-label is slightly clipped
plt.show()

############################################################################################
#Data = pd.DataFrame({"Error Hw (%)":Error_Hw_Met,"Error Test":Error_test_Met}, index = iter_BO_Met)
#mask = paretoset(Data,sense = ["min","min"])
#pareto_Data = Data[mask]
#pareto_Data.plot(x="Error Hw (%)",y="Error Test",style='o')
#print(pareto_Data)
#print(np.array(pareto_Data.index))
#plt.show()
###################################################################################################
Data = pd.DataFrame({"Hw Error2 (%)":Error_Hw_Met,"Time (ms)":Time_met}, index = iter_BO_Met)
mask = paretoset(Data,sense = ["min","min"])
pareto_Data = Data[mask]
pareto_Data.plot(x="Hw Error2 (%)",y="Time (ms)",style='o')
print(pareto_Data)
print(np.array(pareto_Data.index))
plt.show()

