import os
import sys
import numpy as np
import math
from pkgs.read import ReadHLS_Synt
from pkgs.read import ReadHLS_Csim
from pkgs.read import Read_Train_error
#import write_BO_Suggestion

def BO(job_id, pars):
    #####  BO suggested pars  ##########
    #### Network Architecture #########
    NumFiltConv1 = pars["NumFiltConv1"]
    KernelSize = 2 * pars["KernelSize"] + 1
    NumFiltConv2 = pars["NumFiltConv2"]
    fc1 = pars["fc1"]
    fc2 = pars["fc2"]
    ##### Hardware Configurations ###########
    clk = pars["clk"]
    [fixed_total_acc,fixed_total_hl,fixed_total_wb] = pars["fixed_total"]
    [fixed_integer_acc,fixed_integer_hl] = pars["fixed_integer"]
    fixed_integer_wb = 2
    USE_DATAFLOW = pars["USE_DATAFLOW"]
    ON_CHIP = pars["ON_CHIP"]
    CV1_ON_CHIP = ON_CHIP[0]
    CV2_ON_CHIP = ON_CHIP[1]
    FC1_ON_CHIP = ON_CHIP[2]
    FC2_ON_CHIP = ON_CHIP[3]
    FC3_ON_CHIP = ON_CHIP[4]
    ################################# START If w/b is OFF CHIP #################################################################    
    [fixed_integer_wb_cv1,fixed_integer_wb_cv2,fixed_integer_wb_fc1,fixed_integer_wb_fc2,fixed_integer_wb_fc3] = [fixed_integer_wb,fixed_integer_wb,fixed_integer_wb,fixed_integer_wb,fixed_integer_wb]
    [fixed_total_wb_cv1,fixed_total_wb_cv2,fixed_total_wb_fc1,fixed_total_wb_fc2,fixed_total_wb_fc3] = [fixed_total_wb,fixed_total_wb,fixed_total_wb,fixed_total_wb,fixed_total_wb]    
   
    ### Total width = [10-20]: If weights and biases are defined as AXI ports (access from OFF_CHIP memory), bit width must be multiple of 8 (total range = [10-20] => fixed_total_wb = 8 or 16 :     10-14 => 8 ,  15-20=> 16
    ### Integer width = [1-9]: If Integer width for w,b >= 8 , but total width = 8 => Integer width for w,b = 7 (= 8-1)
    if(not(CV1_ON_CHIP)):
        fixed_total_wb_cv1 = int(8*math.floor((fixed_total_wb+1)/8))
        if(fixed_total_wb_cv1 == 8 and fixed_integer_wb>=8):
            fixed_integer_wb_cv1 = 7
    if(not(CV2_ON_CHIP)):
        fixed_total_wb_cv2 = int(8*math.floor((fixed_total_wb+1)/8))        
        if(fixed_total_wb_cv2 == 8 and fixed_integer_wb>=8):
            fixed_integer_wb_cv2 = 7        

    if(not(FC1_ON_CHIP)):
        fixed_total_wb_fc1 = int(8*math.floor((fixed_total_wb+1)/8))        
        if(fixed_total_wb_fc1 == 8 and fixed_integer_wb>=8):
            fixed_integer_wb_fc1 = 7        
    if(not(FC2_ON_CHIP)):
        fixed_total_wb_fc2 = int(8*math.floor((fixed_total_wb+1)/8))        
        if(fixed_total_wb_fc2 == 8 and fixed_integer_wb>=8):
            fixed_integer_wb_fc2 = 7        
    if(not(FC3_ON_CHIP)):
        fixed_total_wb_fc3 = int(8*math.floor((fixed_total_wb+1)/8))        
        if(fixed_total_wb_fc3 == 8 and fixed_integer_wb>=8):
            fixed_integer_wb_fc3 = 7        
    ################################# END If w/b is OFF CHIP ############################
    
    CV1_UNROLL_FACTOR = pow(2,pars["CV1_UNROLL_FACTOR"])
    CV2_UNROLL_FACTOR = pow(2,pars["CV2_UNROLL_FACTOR"])
    #DENSE1_UNROLL_FACTOR = pow(2,pars["DENSE1_UNROLL_FACTOR"])
    #DENSE2_UNROLL_FACTOR = pow(2,pars["DENSE2_UNROLL_FACTOR"])
    #DENSE3_UNROLL_FACTOR = pow(2,pars["DENSE3_UNROLL_FACTOR"])
    
    
    ####################### Write to BO_suggestions.py #################################
    nlines = []
    nlines.append("NumFiltConv1 = " + str(NumFiltConv1[0]) + "\n")
    nlines.append("KernelSizeConv1 = " + str(KernelSize[0]) + "\n")
    nlines.append("NumFiltConv2 = " + str(NumFiltConv2[0]) + "\n")
    nlines.append("KernelSizeConv2 = " + str(KernelSize[0]) + "\n")
    nlines.append("fc1 = " + str(fc1[0]) + "\n")
    nlines.append("fc2 = " + str(fc2[0]) + "\n")
    nlines.append("clk = " + str(clk[0]) + "\n")
    
    nlines.append("fixed_total = [" + str(fixed_total_acc) + ", "+str(fixed_total_hl) + "]\n")
    nlines.append("fixed_integer = [" + str(fixed_integer_acc) + ", "+str(fixed_integer_hl) + "]\n")
    
    nlines.append("fixed_total_wb_cv1 =" + str(fixed_total_wb_cv1) + "\n")
    nlines.append("fixed_total_wb_cv2 =" + str(fixed_total_wb_cv2) + "\n")
    nlines.append("fixed_total_wb_fc1 =" + str(fixed_total_wb_fc1) + "\n")
    nlines.append("fixed_total_wb_fc2 =" + str(fixed_total_wb_fc2) + "\n")
    nlines.append("fixed_total_wb_fc3 =" + str(fixed_total_wb_fc3) + "\n")    
    nlines.append("fixed_integer_wb_cv1 =" + str(fixed_integer_wb_cv1) + "\n")
    nlines.append("fixed_integer_wb_cv2 =" + str(fixed_integer_wb_cv2) + "\n")
    nlines.append("fixed_integer_wb_fc1 =" + str(fixed_integer_wb_fc1) + "\n")
    nlines.append("fixed_integer_wb_fc2 =" + str(fixed_integer_wb_fc2) + "\n")
    nlines.append("fixed_integer_wb_fc3 =" + str(fixed_integer_wb_fc3) + "\n")        
    
    nlines.append("USE_DATAFLOW = " + str(USE_DATAFLOW[0]) + "\n")
    nlines.append("CV1_ON_CHIP = " + str(CV1_ON_CHIP) + "\n")
    nlines.append("CV2_ON_CHIP = " + str(CV2_ON_CHIP) + "\n")
    nlines.append("FC1_ON_CHIP = " + str(FC1_ON_CHIP) + "\n")
    nlines.append("FC2_ON_CHIP = " + str(FC2_ON_CHIP) + "\n")
    nlines.append("FC3_ON_CHIP = " + str(FC3_ON_CHIP) + "\n")

    nlines.append("CV1_UNROLL_FACTOR = " + str(CV1_UNROLL_FACTOR[0]) + "\n")
    nlines.append("CV2_UNROLL_FACTOR = " + str(CV2_UNROLL_FACTOR[0]) + "\n")
    #nlines.append("DENSE1_UNROLL_FACTOR = " + str(DENSE1_UNROLL_FACTOR[0]) + "\n")
    #nlines.append("DENSE2_UNROLL_FACTOR = " + str(DENSE2_UNROLL_FACTOR[0]) + "\n")
    #nlines.append("DENSE3_UNROLL_FACTOR = " + str(DENSE3_UNROLL_FACTOR[0]) + "\n")
        
    def write_line(dir,l):
            f = open(dir, "a")
            f.write(l)
            f.close()
            
    def write2params(dir):
        #write_BO_Suggestion.clean_file(dir)
        f = open(dir,'w').close()
        for i in range(len(nlines)):
            #write_BO_Suggestion.write_line(dir, nlines[i])
            write_line(dir, nlines[i])

    write2params("./pkgs/BO_suggestion.py")

    os.chdir("synt_scripts")
    os.system("python write_HLS.py")
    os.chdir("../")
    
#############################################################################################

    # Start training
    os.system("./training_scripts/run_training.tcl")
    
    # Start C simulation
    #os.system("python ./csim_scripts/csim_multirun.py")
    os.system("./csim_scripts/run_csim_multirun.tcl")
    
    # Start HLS synthesis
    os.system("./synt_scripts/run_HLS_synt.tcl")

    ### Read Training error and Test error
    dirpath_Training = "training_results/results/Accuracy.txt"
    #[Train_error, Test_error] = Read_Train_error(dirpath_Training)
    #Train_error = float(Train_error)
    #Test_error = float(Test_error)
    ### Read HLS accuracy (error), latency, and resource usage
#############################################################
    dirpath_Csim1 = "projects/lenet5_project1/solution1/csim/report/top_nnet_csim.log"
    dirpath_Csim2 = "projects/lenet5_project2/solution1/csim/report/top_nnet_csim.log"
    dirpath_Csim3 = "projects/lenet5_project3/solution1/csim/report/top_nnet_csim.log"
    dirpath_Csim4 = "projects/lenet5_project4/solution1/csim/report/top_nnet_csim.log"
    try:
      Hw_error1 = float(ReadHLS_Csim(dirpath_Csim1))
      Hw_error2 = float(ReadHLS_Csim(dirpath_Csim2))
      Hw_error3 = float(ReadHLS_Csim(dirpath_Csim3))
      Hw_error4 = float(ReadHLS_Csim(dirpath_Csim4))
    except:
      print("ReadHLS_Csim error")
      Hw_error1 = 0
      Hw_error2 = 0
      Hw_error3 = 0
      Hw_error4 = 0
      
    Hw_error = 0.25 * (Hw_error1 + Hw_error2 + Hw_error3 + Hw_error4)
    #Hw_error = Hw_error1
    Hw_error = 100 * Hw_error
    Hw_error = math.exp(abs(Hw_error)) - 1
    
### Read HLS latency, and resource usage
#############################################################
    dirpath_synt = "projects/lenet5_project/solution1/syn/report/top_nnet_csynth.xml"
    
    try:
      OutHLS = ReadHLS_Synt(dirpath_synt)
      Latency = float(OutHLS[0])
      Interval = float(OutHLS[1])
      BRAM_t = OutHLS[2]
      DSP_t = OutHLS[3]
      FF_t = OutHLS[4]
      LUT_t = OutHLS[5]
      URAM_t = OutHLS[6]
      TotalBRAM = OutHLS[7]
      TotalDSP = OutHLS[8]
      TotalFF = OutHLS[9]
      TotalLUT = OutHLS[10]
      Targetclk = OutHLS[11]
      EstClk = OutHLS[12]
      Uncertainty = OutHLS[13]
    except:
      print("ReadHLS_Synt error")
      Latency = 0
      Interval = 0
      BRAM_t = 0
      DSP_t = 0
      FF_t = 0
      LUT_t = 0
      URAM_t = 0
      TotalBRAM = 0
      TotalDSP = 0
      TotalFF = 0
      TotalLUT = 0
      Targetclk = 0
      EstClk = 0
      Uncertainty = 0

    #### to limit resource usage (0 < Resource limit <= 1)
    Resource_Limit = 1 # 0 : 0% = 1 : 100% of the selected FPGA resource

    BRAM = float(Resource_Limit * TotalBRAM - BRAM_t)
    DSP = float(Resource_Limit * TotalDSP - DSP_t)
    FF = float(Resource_Limit * TotalFF - FF_t)
    LUT = float(Resource_Limit * TotalLUT - LUT_t)

    Time = (Latency * EstClk)
    Interval = (Interval * EstClk)
    clk_meet = float(EstClk - (Targetclk - Uncertainty))
    error_meet = float(10 - math.log(Hw_error + 1))


    return {
#        "Train_error"   : Train_error,
#        "Test_error"    : Test_error,
        "Hw_error"      : Hw_error,
        "Latency"       : Time,
        "Interval"      : Interval,
        "clk_meet"      : clk_meet,
        "error_meet"    : error_meet,
        "BRAM"          : BRAM,
        "DSP"           : DSP,
        "FF"            :FF,
        "LUT"           : LUT
    }

def main(job_id, pars):
    print("pars:", pars)
    try:
        return BO(job_id, pars)
    except Exception as ex:
        print ex
        print 'An error occurred in HLS'
        return np.nan
