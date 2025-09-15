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
