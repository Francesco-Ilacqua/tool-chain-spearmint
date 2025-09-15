#ifndef PARAMETERS_H_
#define PARAMETERS_H_

#include "nnet_utils/nnet_helpers.h"
#include "nnet_utils/nnet_conv2d.h"
#include "nnet_utils/nnet_pooling.h"
#include "nnet_utils/nnet_dense.h"

#include "weights_arrays/w_cv1.h"
#include "weights_arrays/b_cv1.h"

#include "weights_arrays/w_cv2.h"
#include "weights_arrays/b_cv2.h"

#include "weights_arrays/w_fc1.h"
#include "weights_arrays/b_fc1.h"

#include "weights_arrays/w_fc2.h"
#include "weights_arrays/b_fc2.h"

#include "weights_arrays/w_fc3.h"
#include "weights_arrays/b_fc3.h"

struct config_cv1 : nnet::conv2d_config {
	static const int activation = RELU;
    static const unsigned pad_top = 0;
    static const unsigned pad_bottom = 0;
    static const unsigned pad_left = 0;
    static const unsigned pad_right = 0;
    static const unsigned in_height = N_INPUT_1;
    static const unsigned in_width = N_INPUT_2;
    static const unsigned n_chan = N_INPUT_3;
    static const unsigned filt_height = KERNEL_SIZE_CV1;
    static const unsigned filt_width = KERNEL_SIZE_CV1;
    static const unsigned kernel_size = filt_height * filt_width;
    static const unsigned n_filt = N_FILT_cv1;
    static const unsigned stride_height = STRIDE_CV1;
    static const unsigned stride_width = STRIDE_CV1;
    static const unsigned out_height = OUT_HEIGHT_cv1;
    static const unsigned out_width = OUT_WIDTH_cv1;
    static const bool unroll = UNROLL_CV1_FLAG;
    static const unsigned filt_block = CV1_UNROLL_FACTOR; //if unroll=false => filt_block = 1
    typedef acc_t accum_t;
    typedef conv2d_bias_cv1_t bias_t;
    typedef conv2d_weight_cv1_t weight_t;
};


// max_pooling2d
struct config_pooling1 : nnet::max_pooling_config {
    static const unsigned in_height = OUT_HEIGHT_cv1;
    static const unsigned in_width = OUT_WIDTH_cv1;
    static const unsigned n_filt = N_FILT_cv1;
    static const unsigned stride_height = POOL1_STRIDE;
    static const unsigned stride_width = POOL1_STRIDE;
    static const unsigned pool_height = POOL1_SIZE;
    static const unsigned pool_width = POOL1_SIZE;
    static const unsigned out_height = OUT_HEIGHT_pool1;
    static const unsigned out_width = OUT_WIDTH_pool1;
    static const unsigned pad_top = 0;
    static const unsigned pad_bottom = 0;
    static const unsigned pad_left = 0;
    static const unsigned pad_right = 0;
};

struct config_cv2 : nnet::conv2d_config {
	static const int activation = RELU;
    static const unsigned pad_top = 0;
    static const unsigned pad_bottom = 0;
    static const unsigned pad_left = 0;
    static const unsigned pad_right = 0;
    static const unsigned in_height = OUT_HEIGHT_pool1;
    static const unsigned in_width = OUT_WIDTH_pool1;
    static const unsigned n_chan =  N_FILT_cv1;
    static const unsigned filt_height = KERNEL_SIZE_CV2;
    static const unsigned filt_width = KERNEL_SIZE_CV2;
    static const unsigned kernel_size = filt_height * filt_width;
    static const unsigned n_filt = N_FILT_cv2;
    static const unsigned stride_height = STRIDE_CV2;
    static const unsigned stride_width = STRIDE_CV2;
    static const unsigned out_height = OUT_HEIGHT_cv2;
    static const unsigned out_width = OUT_WIDTH_cv2;
    typedef acc_t accum_t;
    static const bool unroll = UNROLL_CV2_FLAG;
    static const unsigned filt_block = CV2_UNROLL_FACTOR;
    typedef conv2d_bias_cv2_t bias_t;
    typedef conv2d_weight_cv2_t weight_t;
};

// max_pooling2d
struct config_pooling2 : nnet::max_pooling_config {
    static const unsigned in_height = OUT_HEIGHT_cv2;
    static const unsigned in_width = OUT_WIDTH_cv2;
    static const unsigned n_filt = N_FILT_cv2;
    static const unsigned stride_height = POOL2_STRIDE;
    static const unsigned stride_width = POOL2_STRIDE;
    static const unsigned pool_height = POOL2_SIZE;
    static const unsigned pool_width = POOL2_SIZE;
    static const unsigned out_height = OUT_HEIGHT_pool2;
    static const unsigned out_width = OUT_WIDTH_pool2;
    static const unsigned pad_top = 0;
    static const unsigned pad_bottom = 0;
    static const unsigned pad_left = 0;
    static const unsigned pad_right = 0;
};

// dense1
struct config_dense1 : nnet::dense_config {
    static const int activation = RELU;
    static const unsigned n_in = OUT_HEIGHT_pool2*OUT_WIDTH_pool2*N_FILT_cv2;
    static const unsigned n_out = OUT_Dense1;
    static const bool unroll = UNROLL_DENSE1_FLAG;
    static const unsigned unroll_factor = DENSE1_UNROLL_FACTOR;
    typedef acc_t accum_t;
    typedef dense_bias_fc1_t bias_t;
    typedef dense_weight_fc1_t weight_t;
    typedef ap_uint<1> index_t;
};

// dense2
struct config_dense2 : nnet::dense_config {
    static const unsigned n_in = OUT_Dense1;
    static const unsigned n_out = OUT_Dense2;
    static const int activation = RELU;
    static const bool unroll = UNROLL_DENSE2_FLAG;
    static const unsigned unroll_factor = DENSE2_UNROLL_FACTOR;
    typedef acc_t accum_t;
    typedef dense_bias_fc2_t bias_t;
    typedef dense_weight_fc2_t weight_t;
    typedef ap_uint<1> index_t;
};

// dense3
struct config_dense3 : nnet::dense_config {
    static const unsigned n_in = OUT_Dense2;
    static const unsigned n_out = OUT_Dense3;
    static const int activation = SOFTMAX;
    static const bool unroll = UNROLL_DENSE3_FLAG;
    static const unsigned unroll_factor = DENSE3_UNROLL_FACTOR;
    typedef acc_t accum_t;
    typedef dense_bias_fc3_t bias_t;
    typedef dense_weight_fc3_t weight_t;
    typedef ap_uint<1> index_t;

};

#endif
