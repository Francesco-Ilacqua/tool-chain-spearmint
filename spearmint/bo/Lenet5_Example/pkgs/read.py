def ReadHLS_Synt(dirpathHLS):
  import re
  import os
  patternLatency = re.compile("<Worst-caseLatency>")
  patternInterval = re.compile("<Interval-max>")
  patternTargetClk = re.compile("<TargetClockPeriod>")
  patternEstClk = re.compile("<EstimatedClockPeriod>")
  patternUncert = re.compile("<ClockUncertainty>")
  patternResourceStart = re.compile("<Resources>")
  patternResourceEnd = re.compile("</Resources>")
  patternBRAM = re.compile("<BRAM_18K>")
  #patternDSP = re.compile("<DSP48E>") # Vivado
  patternDSP = re.compile("<DSP>") # Vitis HLS
  patternFF = re.compile("<FF>")
  patternLUT = re.compile("<LUT>")
  patternURAM = re.compile("<URAM>")
  patternAvailableRes = "<AvailableResources>"

  uram_flag = False
  URAM = 0

  if os.path.exists(dirpathHLS):
    with open (dirpathHLS, 'r') as f:
      for line in f:
        if("</Resources>" in line):
          break
        if patternTargetClk.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Targetclk = line[(x1+1):x2]
        if patternUncert.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Uncertainty = line[(x1+1):x2]
        if patternEstClk.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          EstClk = line[(x1+1):x2]
        if patternLatency.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Latency = line[(x1+1):x2]
        if patternInterval.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Interval = line[(x1+1):x2]
        if patternBRAM.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          BRAM = line[(x1+1):x2]
        if patternDSP.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          DSP = line[(x1+1):x2]
        if patternFF.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          FF = line[(x1+1):x2]
        if patternLUT.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          LUT = line[(x1+1):x2]
        if patternURAM.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          URAM = line[(x1+1):x2]
      f.close()
    with open (dirpathHLS, 'r') as f:
      for line in f:
        if patternAvailableRes in line:
          x = f.next()
          x1 = x.find('>')
          x2 = x.find('</')
          TotalBRAM = x[(x1+1):x2]

          x = f.next()
          x1 = x.find('>')
          x2 = x.find('</')
          TotalDSP = x[(x1+1):x2]

          x = f.next()
          x1 = x.find('>')
          x2 = x.find('</')
          TotalFF = x[(x1+1):x2]


          x = f.next()
          x1 = x.find('>')
          x2 = x.find('</')
          TotalLUT = x[(x1+1):x2]
      
          if uram_flag:
            x = f.next()
            x1 = x.find('>')
            x2 = x.find('</')
            TotalURAM = x[(x1+1):x2]
      f.close()
  else:
    print "Synthesis Error!\n"

#  with open (dirpath2, 'r') as f:
#    for line in f:
#      if patternHwError.match(line):
#        Hw_Acc_Error = line[21:]
  ### Read Accuracy
  Latency = int(Latency)
  Interval = int(Interval)
  BRAM = int(BRAM)
  DSP = int(DSP)
  FF = int(FF)
  LUT = int(LUT)
  URAM = int(URAM)
  TotalBRAM = int(TotalBRAM)
  TotalDSP = int(TotalDSP)
  TotalFF =int(TotalFF)
  TotalLUT = int(TotalLUT)
  Targetclk = float(Targetclk)
  Uncertainty = float(Uncertainty)
  EstClk = float(EstClk)
#  Hw_Acc_Error = float(Hw_Acc_Error)
  return Latency, Interval, BRAM, DSP, FF, LUT, URAM, TotalBRAM, TotalDSP, TotalFF, TotalLUT, Targetclk, EstClk, Uncertainty

def ReadHLS_Csim(dirpath):
  import re
  import os
  pattern_Hw_error = re.compile("<error>")
  if os.path.exists(dirpath):
    with open(dirpath, 'r') as f:
      for line in f:
        if pattern_Hw_error.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Hw_error = line[(x1 + 1):x2]
  else:
    print "Csimulation Error!\n"
  return Hw_error

def Read_Train_error(dirpath):
  import re
  import os
  pattern_Train_error = re.compile("<Train_error>")
  pattern_Test_error = re.compile("<Test_error>")
  if os.path.exists(dirpath):
    with open(dirpath, 'r') as f:
      for line in f:
        if pattern_Train_error.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Train_error = line[(x1 + 1):x2]
        if pattern_Test_error.match(line):
          x1 = line.find('>')
          x2 = line.find('</')
          Test_error = line[(x1 + 1):x2]
  else:
    print "Training problem!\n"
  return Train_error, Test_error
