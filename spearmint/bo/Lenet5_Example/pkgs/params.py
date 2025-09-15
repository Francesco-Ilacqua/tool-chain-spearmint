from math import floor
### Network Architecture
import BO_suggestion

Ntest = 1000

NumFiltConv1 = BO_suggestion.NumFiltConv1
KernelSizeConv1 = BO_suggestion.KernelSizeConv1
StridesConv1 = 1
In_channels = 1

NumFiltConv2 = BO_suggestion.NumFiltConv2
KernelSizeConv2 = BO_suggestion.KernelSizeConv2
StridesConv2 = 1

Pool1_size = 2
Pool1_strides = 2

Pool2_size = 2
Pool2_strides = 2

fc1 = BO_suggestion.fc1
fc2 = BO_suggestion.fc2
Num_class = 10

Conv1_output_size = int(floor((32 - KernelSizeConv1 + StridesConv1)/ StridesConv1)) #assume that kernel size is odd
Pool1_output_size = int(floor((Conv1_output_size - Pool1_size + Pool1_strides) / Pool1_strides))
Conv2_output_size = int(floor((Pool1_output_size - KernelSizeConv2 + StridesConv2)/ StridesConv2))
Pool2_output_size = int(floor((Conv2_output_size - Pool2_size + Pool2_strides) / Pool2_strides))

Conv_layers = [0,2]
FC_layers = [5,6,7]

##### Hardware configurations
#clock period (ns)
clk = BO_suggestion.clk
#define FIXED_POINT 0 ///if 0 => floating point design
FIXED_POINT = 1

### Fixed Precision for Input and Output ap_ufixed <8,1,AP_SAR>
input_prec = [8,1]
output_prec = [8,1]
####################################################
acc_prec = [BO_suggestion.fixed_total[0],BO_suggestion.fixed_integer[0]]
exp_prec = [BO_suggestion.fixed_total[0],BO_suggestion.fixed_integer[0]] #### exponential precision = acc precision (without AP_SAT)
layers_prec = [BO_suggestion.fixed_total[1],BO_suggestion.fixed_integer[1]]
wb_prec_cv1 = [BO_suggestion.fixed_total_wb_cv1,BO_suggestion.fixed_integer_wb_cv1]
wb_prec_cv2 = [BO_suggestion.fixed_total_wb_cv2,BO_suggestion.fixed_integer_wb_cv2]
wb_prec_fc1 = [BO_suggestion.fixed_total_wb_fc1,BO_suggestion.fixed_integer_wb_fc1]
wb_prec_fc2 = [BO_suggestion.fixed_total_wb_fc2,BO_suggestion.fixed_integer_wb_fc2]
wb_prec_fc3 = [BO_suggestion.fixed_total_wb_fc3,BO_suggestion.fixed_integer_wb_fc3]
#define USE_DATAFLOW 1
USE_DATAFLOW = BO_suggestion.USE_DATAFLOW

#define CV1_ON_CHIP 1
#define CV2_ON_CHIP 1
#define FC1_ON_CHIP 1
#define FC2_ON_CHIP 1
#define FC3_ON_CHIP 1
CV1_ON_CHIP = BO_suggestion.CV1_ON_CHIP
CV2_ON_CHIP = BO_suggestion.CV2_ON_CHIP
FC1_ON_CHIP = BO_suggestion.FC1_ON_CHIP
FC2_ON_CHIP =BO_suggestion.FC2_ON_CHIP
FC3_ON_CHIP = BO_suggestion.FC3_ON_CHIP

#define UNROLL_CV1_FLAG true
#define CV1_UNROLL_FACTOR 2
CV1_UNROLL_FACTOR = BO_suggestion.CV1_UNROLL_FACTOR
if(CV1_UNROLL_FACTOR>1):
    UNROLL_CV1_FLAG = "true"
else:
    UNROLL_CV1_FLAG = "false"

#define UNROLL_CV2_FLAG true
#define CV2_UNROLL_FACTOR 4
CV2_UNROLL_FACTOR = BO_suggestion.CV2_UNROLL_FACTOR
if(CV2_UNROLL_FACTOR>1):
    UNROLL_CV2_FLAG = "true"
else:
    UNROLL_CV2_FLAG = "false"

#define UNROLL_DENSE1_FLAG true
#define DENSE1_UNROLL_FACTOR 2

#DENSE1_UNROLL_FACTOR = BO_suggestion.DENSE1_UNROLL_FACTOR
DENSE1_UNROLL_FACTOR = 1 # No Unrolling
if(DENSE1_UNROLL_FACTOR>1):
    UNROLL_DENSE1_FLAG = "true"
else:
    UNROLL_DENSE1_FLAG = "false"

#define UNROLL_DENSE2_FLAG false
#define DENSE2_UNROLL_FACTOR 2

#DENSE2_UNROLL_FACTOR = BO_suggestion.DENSE2_UNROLL_FACTOR
DENSE2_UNROLL_FACTOR = 1 # No unrolling
if(DENSE2_UNROLL_FACTOR>1):
    UNROLL_DENSE2_FLAG = "true"
else:
    UNROLL_DENSE2_FLAG = "false"

#define UNROLL_DENSE3_FLAG false
#define DENSE3_UNROLL_FACTOR 2
#DENSE3_UNROLL_FACTOR = BO_suggestion.DENSE3_UNROLL_FACTOR
DENSE3_UNROLL_FACTOR = 1 # No unrolling
if(DENSE3_UNROLL_FACTOR>1):
    UNROLL_DENSE3_FLAG = "true"
else:
    UNROLL_DENSE3_FLAG = "false"


