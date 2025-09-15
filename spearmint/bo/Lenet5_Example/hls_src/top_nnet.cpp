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
#include <iostream>

#include "top_nnet.h"
#include "define.h"
#include "parameters.h"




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
) {


#pragma HLS INTERFACE m_axi depth=10000 port=conv2d_input offset=slave bundle=gmem0
#pragma HLS INTERFACE m_axi depth=10000 port=layer5_out offset=slave bundle=gmem0

#if(CV1_ON_CHIP)
	if(config_cv1::unroll){
		const int uf_cv1 = config_cv1::filt_block;
		#pragma HLS ARRAY_PARTITION variable=wt_cv1 cyclic factor=uf_cv1 dim=1
		if(uf_cv1>N_FILT_cv1){
			#pragma HLS ARRAY_PARTITION variable=bt_cv1 complete dim=1
		}
		else{
			#pragma HLS ARRAY_PARTITION variable=bt_cv1 cyclic factor=uf_cv1 dim=1
		}		
	}
#endif
#if(CV2_ON_CHIP)
	if(config_cv2::unroll){
		const int uf_cv2 = config_cv2::filt_block;
		#pragma HLS ARRAY_PARTITION variable=wt_cv2 cyclic factor=uf_cv2 dim=1
		if(uf_cv2>N_FILT_cv2){
			#pragma HLS ARRAY_PARTITION variable=bt_cv2 complete dim=1
		}
		else{
			#pragma HLS ARRAY_PARTITION variable=bt_cv2 cyclic factor=uf_cv2 dim=1
		}		
	}
#endif
#if(FC1_ON_CHIP)
	if(config_dense1::unroll){
		const int uf1 = config_dense1::unroll_factor;
		#pragma HLS ARRAY_PARTITION variable=wt_fc1 cyclic factor=uf1 dim=1
		if(uf1>OUT_Dense1){
			#pragma HLS ARRAY_PARTITION variable=bt_fc1 complete dim=1
		}
		else{
			#pragma HLS ARRAY_PARTITION variable=bt_fc1 cyclic factor=uf1 dim=1
		}	
	
	}
#endif
#if(FC2_ON_CHIP)
	if(config_dense2::unroll){
		const int uf2 = config_dense2::unroll_factor;
		#pragma HLS ARRAY_PARTITION variable=wt_fc2 cyclic factor=uf2 dim=1
		if(uf2>OUT_Dense2){
			#pragma HLS ARRAY_PARTITION variable=bt_fc2 complete dim=1
		}
		else{
			#pragma HLS ARRAY_PARTITION variable=bt_fc2 cyclic factor=uf2 dim=1	
		}	
	}
#endif
#if(FC3_ON_CHIP)
	if(config_dense3::unroll){
		const int uf3 = config_dense3::unroll_factor;
		#pragma HLS ARRAY_PARTITION variable=wt_fc3 cyclic factor=uf3 dim=1	
		if(uf3>OUT_Dense3){
			#pragma HLS ARRAY_PARTITION variable=bt_fc3 complete dim=1
		}
		else{
			#pragma HLS ARRAY_PARTITION variable=bt_fc3 cyclic factor=uf3 dim=1	
		}
	}
#endif


#if(!CV1_ON_CHIP)
	#pragma HLS INTERFACE m_axi depth=10000 port=wt_cv1 offset=slave bundle=gmem1
	#pragma HLS INTERFACE m_axi depth=10000 port=bt_cv1 offset=slave bundle=gmem1
#endif

#if(!CV2_ON_CHIP)

	#ifdef PORTS_LIMIT
		#pragma HLS INTERFACE m_axi depth=10000 port=wt_cv2 offset=slave bundle=gmem1
		#pragma HLS INTERFACE m_axi depth=10000 port=bt_cv2 offset=slave bundle=gmem1
	#else
		#pragma HLS INTERFACE m_axi depth=10000 port=wt_cv2 offset=slave bundle=gmem2
		#pragma HLS INTERFACE m_axi depth=10000 port=bt_cv2 offset=slave bundle=gmem2
	#endif

#endif

#if(!FC1_ON_CHIP)
	#ifdef PORTS_LIMIT
		#pragma HLS INTERFACE m_axi depth=10000 port=wt_fc1 offset=slave bundle=gmem1
		#pragma HLS INTERFACE m_axi depth=10000 port=bt_fc1 offset=slave bundle=gmem1
	#else
		#pragma HLS INTERFACE m_axi depth=10000 port=wt_fc1 offset=slave bundle=gmem3
		#pragma HLS INTERFACE m_axi depth=10000 port=bt_fc1 offset=slave bundle=gmem3
	#endif
#endif

#if(!FC2_ON_CHIP)
	#ifdef PORTS_LIMIT
	#pragma HLS INTERFACE m_axi depth=10000 port=wt_fc2 offset=slave bundle=gmem1
	#pragma HLS INTERFACE m_axi depth=10000 port=bt_fc2 offset=slave bundle=gmem1
	#else
	#pragma HLS INTERFACE m_axi depth=10000 port=wt_fc2 offset=slave bundle=gmem4
	#pragma HLS INTERFACE m_axi depth=10000 port=bt_fc2 offset=slave bundle=gmem4
	#endif
#endif
#if(!FC3_ON_CHIP)
	#ifdef PORTS_LIMIT
		#pragma HLS INTERFACE m_axi depth=10000 port=wt_fc3 offset=slave bundle=gmem1
		#pragma HLS INTERFACE m_axi depth=10000 port=bt_fc3 offset=slave bundle=gmem1
	#else
		#pragma HLS INTERFACE m_axi depth=10000 port=wt_fc3 offset=slave bundle=gmem5
		#pragma HLS INTERFACE m_axi depth=10000 port=bt_fc3 offset=slave bundle=gmem5
	#endif
#endif



    // ****************************************
    // NETWORK INSTANTIATION
    // ****************************************
#ifndef PORTS_LIMIT
	#if(USE_DATAFLOW==1)
		#pragma HLS DATAFLOW
	#endif
#endif

#ifndef __SYNTHESIS__

	nnet::load_weights_from_txt<conv2d_weight_cv1_t, N_FILT_cv1, (KERNEL_SIZE_CV1*KERNEL_SIZE_CV1)>(wt_cv1, "w_cv1.txt");
	nnet::load_weights_from_txt<conv2d_bias_cv1_t, N_FILT_cv1,1> (bt_cv1, "b_cv1.txt");

	nnet::load_weights_from_txt<conv2d_weight_cv2_t, N_FILT_cv2, (KERNEL_SIZE_CV2*KERNEL_SIZE_CV2*N_FILT_cv1)>(wt_cv2, "w_cv2.txt");
	nnet::load_weights_from_txt<conv2d_bias_cv2_t, N_FILT_cv2,1> (bt_cv2, "b_cv2.txt");

	nnet::load_weights_from_txt<dense_weight_fc1_t, OUT_HEIGHT_pool2*OUT_WIDTH_pool2*N_FILT_cv2, OUT_Dense1>(wt_fc1, "w_fc1.txt");
	nnet::load_weights_from_txt<dense_bias_fc1_t, OUT_Dense1,1> (bt_fc1, "b_fc1.txt");

	nnet::load_weights_from_txt<dense_weight_fc2_t,OUT_Dense1 , OUT_Dense2>(wt_fc2, "w_fc2.txt");
	nnet::load_weights_from_txt<dense_bias_fc2_t, OUT_Dense2,1> (bt_fc2, "b_fc2.txt");

	nnet::load_weights_from_txt<dense_weight_fc3_t,OUT_Dense2 , OUT_Dense3>(wt_fc3, "w_fc3.txt");
	nnet::load_weights_from_txt<dense_bias_fc3_t, OUT_Dense3,1> (bt_fc3, "b_fc3.txt");

#endif

    layer1_t layer1_out[OUT_HEIGHT_cv1 * OUT_WIDTH_cv1 * N_FILT_cv1];
    layer1_t layer1_out_pool[OUT_HEIGHT_pool1 * OUT_WIDTH_pool1 * N_FILT_cv1];
    layer2_t layer2_out[OUT_HEIGHT_cv2 * OUT_WIDTH_cv2 * N_FILT_cv2];
    layer2_t layer2_out_pool[OUT_HEIGHT_pool2 * OUT_WIDTH_pool2 * N_FILT_cv2];
    layer3_t layer3_out[OUT_Dense1];
	layer4_t layer4_out[OUT_Dense2];

	nnet::conv_2d<input_t, layer1_t, config_cv1>(conv2d_input, layer1_out, wt_cv1, bt_cv1); // conv2d_1
	nnet::max_pooling <layer1_t, layer1_t, config_pooling1> (layer1_out, layer1_out_pool);// max_pooling_1
	nnet::conv_2d<layer1_t, layer2_t, config_cv2>(layer1_out_pool, layer2_out, wt_cv2, bt_cv2); // conv2d_2
	nnet::max_pooling <layer2_t, layer2_t, config_pooling2> (layer2_out, layer2_out_pool);// max_pooling_2
	nnet::dense <layer2_t, layer3_t, config_dense1> (layer2_out_pool, layer3_out,wt_fc1,bt_fc1);// dense1
	nnet::dense <layer3_t, layer4_t, config_dense2> (layer3_out, layer4_out,wt_fc2,bt_fc2);// dense2
	nnet::dense <layer4_t, result_t, config_dense3> (layer4_out, layer5_out,wt_fc3,bt_fc3);// dense3

}
