#ifndef DEFINE_H_
#define DEFINE_H_

#include "ap_fixed.h"

#define Ntest 250
#define FIXED_POINT 1/// if 0 => floating point design
typedef ap_ufixed<8,1,AP_TRN,AP_SAT> fix_input_t;
typedef ap_ufixed<8,1,AP_TRN,AP_SAT> fix_output_t;
typedef ap_fixed<19,9,AP_TRN,AP_SAT> fix_acc_t;
typedef ap_fixed<19,9> fix_exp;
typedef ap_fixed<15,8,AP_TRN,AP_SAT> fix_layers_t;
typedef ap_fixed<12,2,AP_TRN,AP_SAT> fix_wb_cv1_t;

typedef ap_fixed<8,2,AP_TRN,AP_SAT> fix_wb_cv2_t;

typedef ap_fixed<12,2,AP_TRN,AP_SAT> fix_wb_fc1_t;

typedef ap_fixed<12,2,AP_TRN,AP_SAT> fix_wb_fc2_t;

typedef ap_fixed<12,2,AP_TRN,AP_SAT> fix_wb_fc3_t;

#define USE_DATAFLOW 1

#define CV1_ON_CHIP 1
#define CV2_ON_CHIP 0
#define FC1_ON_CHIP 1
#define FC2_ON_CHIP 1
#define FC3_ON_CHIP 1

#define UNROLL_CV1_FLAG true
#define CV1_UNROLL_FACTOR 8

#define UNROLL_CV2_FLAG false
#define CV2_UNROLL_FACTOR 1

#define UNROLL_DENSE1_FLAG false
#define DENSE1_UNROLL_FACTOR 1

#define UNROLL_DENSE2_FLAG false
#define DENSE2_UNROLL_FACTOR 1

#define UNROLL_DENSE3_FLAG false
#define DENSE3_UNROLL_FACTOR 1

#define RELU 1
#define LEAKY_RELU 2
#define SIGMOID 3
#define SOFTMAX 4
#define TANH 5

//Input
#define N_INPUT_1 32
#define N_INPUT_2 32
#define N_INPUT_3 1
//conv2d layer1
#define OUT_HEIGHT_cv1 28
#define OUT_WIDTH_cv1 28
#define N_FILT_cv1 13
#define KERNEL_SIZE_CV1 5
#define STRIDE_CV1 1
#define ACTIVATION_CV1 RELU
/// Pool1 layer
#define POOL1_SIZE 2
#define POOL1_STRIDE 2
#define OUT_HEIGHT_pool1 14
#define OUT_WIDTH_pool1 14
////conv2d layer2
#define OUT_HEIGHT_cv2 10
#define OUT_WIDTH_cv2 10
#define N_FILT_cv2 17
#define KERNEL_SIZE_CV2 5
#define STRIDE_CV2 1
#define ACTIVATION_CV2 RELU
//// Pool2 layer
#define POOL2_SIZE 2
#define POOL2_STRIDE 2
#define OUT_HEIGHT_pool2 5
#define OUT_WIDTH_pool2 5
/// Dense layers
#define OUT_Dense1 63
#define OUT_Dense2 123
#define OUT_Dense3 10
/// Use datalflow only if AXI ports are not shared
#define NumPorts 5 - (CV1_ON_CHIP + CV2_ON_CHIP + FC1_ON_CHIP + FC2_ON_CHIP + FC3_ON_CHIP)
#if(NumPorts>3) // one port is used for I/O => 3 + 1 = 4 maximum HP ports in Zynq Zedboard
	#define PORTS_LIMIT 1
#endif
///Use fixed-point or floating-point
#if(FIXED_POINT)
// Inputs and Outputs type
typedef fix_input_t input_t;
typedef fix_output_t result_t;
/// Accumulator type
typedef fix_acc_t acc_t;
//// exponential type
typedef fix_exp exp_t;
typedef fix_layers_t layer1_t;
typedef fix_layers_t layer2_t;
typedef fix_layers_t layer3_t;
typedef fix_layers_t layer4_t;
/// Weights and Biases type
typedef fix_wb_cv1_t conv2d_bias_cv1_t;
typedef fix_wb_cv1_t conv2d_weight_cv1_t;
typedef fix_wb_cv2_t conv2d_bias_cv2_t;
typedef fix_wb_cv2_t conv2d_weight_cv2_t;
typedef fix_wb_fc1_t dense_bias_fc1_t;
typedef fix_wb_fc1_t dense_weight_fc1_t;
typedef fix_wb_fc2_t dense_bias_fc2_t;
typedef fix_wb_fc2_t dense_weight_fc2_t;
typedef fix_wb_fc3_t dense_bias_fc3_t;
typedef fix_wb_fc3_t dense_weight_fc3_t;


#else
// Inputs and Outputs type
typedef float input_t;
typedef float result_t;
typedef float layer1_t;
typedef float layer2_t;
typedef float layer3_t;
typedef float layer4_t;
/// Weights and Biases type
typedef float conv2d_bias_cv1_t;
typedef float conv2d_weight_cv1_t;
typedef float conv2d_bias_cv2_t;
typedef float conv2d_weight_cv2_t;
typedef float dense_bias_fc1_t;
typedef float dense_weight_fc1_t;
typedef float dense_bias_fc2_t;
typedef float dense_weight_fc2_t;
typedef float dense_bias_fc3_t;
typedef float dense_weight_fc3_t;
/// Accumulator type
typedef float acc_t;
//// exponential type
typedef float exp_t;
#endif

#endif
