//
//    rfnoc-hls-neuralnet: Vivado HLS code for neural-net building blocks
//
//    Copyright (C) 2017 EJ Kreinar
//
//    This program is free software: you can redistribute it and/or modify
//    it under the terms of the GNU General Public License as published by
//    the Free Software Foundation, either version 3 of the License, or
//    (at your option) any later version.
//
//    This program is distributed in the hope that it will be useful,
//    but WITHOUT ANY WARRANTY; without even the implied warranty of
//    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
//    GNU General Public License for more details.
//
//    You should have received a copy of the GNU General Public License
//    along with this program.  If not, see <http://www.gnu.org/licenses/>.
//

#ifndef MYPROJECT_H_
#define MYPROJECT_H_

#include "ap_int.h"
#include "ap_fixed.h"
#include "hls_stream.h"
#include <hls_math.h>
#include "define.h"


// Prototype of top level function for C-synthesis
void top_nnet(
	    input_t conv2d_input[N_INPUT_1*N_INPUT_2*N_INPUT_3],
		result_t layer5_out[OUT_Dense3]
#if(!CV1_ON_CHIP)
	,conv2d_weight_cv1_t wt_cv1[(KERNEL_SIZE_CV1*KERNEL_SIZE_CV1*N_FILT_cv1)], conv2d_bias_cv1_t bt_cv1[N_FILT_cv1]
#endif
#if(!CV2_ON_CHIP)
	,conv2d_weight_cv2_t wt_cv2[(KERNEL_SIZE_CV2*KERNEL_SIZE_CV2*N_FILT_cv2*N_FILT_cv1)], conv2d_bias_cv2_t bt_cv2[N_FILT_cv2]
#endif
#if(!FC1_ON_CHIP)
	,dense_weight_fc1_t wt_fc1[OUT_HEIGHT_pool2*OUT_WIDTH_pool2*N_FILT_cv2*OUT_Dense1], dense_bias_fc1_t bt_fc1[OUT_Dense1]
#endif
#if(!FC2_ON_CHIP)
	,dense_weight_fc2_t wt_fc2[OUT_Dense1*OUT_Dense2], dense_bias_fc2_t bt_fc2[OUT_Dense2]
#endif
#if(!FC3_ON_CHIP)
	,dense_weight_fc3_t wt_fc3[OUT_Dense2*OUT_Dense3], dense_bias_fc3_t bt_fc3[OUT_Dense3]
#endif
);

#endif
