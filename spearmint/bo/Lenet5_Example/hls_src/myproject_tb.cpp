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
#include <fstream>
#include <iostream>
#include <algorithm>
#include <vector>
#include <map>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#include "top_nnet.h"
#include "nnet_utils/nnet_helpers.h"

#define Ntest4 Ntest*4
namespace nnet {
    bool trace_enabled = true;
    std::map<std::string, void *> *trace_outputs = NULL;
    size_t trace_type_size = sizeof(double);
}

template<typename T>
struct res{
    T maxVal;
    int index_max;
 };
 template<typename T, int N>
 res<T> max_vec(T x[N]){
    res<T> out;
    T y = x[0];
    int index = 0;
    for(int i = 1;i<N;i++){
        index = x[i]>y?i:index;
        y = x[i]>y?x[i]:y;
    }
    out.maxVal = y;
    out.index_max = index;
    return out;
}

int main(int argc, char **argv)
{


	conv2d_weight_cv1_t w_cv1[(KERNEL_SIZE_CV1*KERNEL_SIZE_CV1*N_FILT_cv1)];
	conv2d_bias_cv1_t b_cv1[N_FILT_cv1];
	conv2d_weight_cv2_t w_cv2[(KERNEL_SIZE_CV2*KERNEL_SIZE_CV2*N_FILT_cv2*N_FILT_cv1)];
	conv2d_bias_cv2_t b_cv2[N_FILT_cv2];
	dense_weight_fc1_t w_fc1[(OUT_HEIGHT_pool2*OUT_WIDTH_pool2*N_FILT_cv2*OUT_Dense1)];
	dense_bias_fc1_t b_fc1[OUT_Dense1];
	dense_weight_fc2_t w_fc2[(OUT_Dense1*OUT_Dense2)];
	dense_bias_fc2_t b_fc2[OUT_Dense2];
	dense_weight_fc3_t w_fc3[(OUT_Dense2*OUT_Dense3)];
	dense_bias_fc3_t b_fc3[OUT_Dense3];

	static input_t TestX[Ntest4 * N_INPUT_1*N_INPUT_2*N_INPUT_3];
    input_t conv2d_input[N_INPUT_1*N_INPUT_2*N_INPUT_3];
    result_t layer_output[OUT_Dense3];
    static result_t Hw_outputs[Ntest4][OUT_Dense3];
    result_t Hw_out_sample[OUT_Dense3];
    static float ref_Sw[Ntest4*OUT_Dense3];
    float ref_Sw_sample[OUT_Dense3];
    float diff;
    float error = 0;

    nnet::load_inputs_from_txt<input_t, Ntest4, (N_INPUT_1*N_INPUT_2*N_INPUT_3)> (TestX, "TestX.txt");

    for(int i = 0; i<Ntest4;i++){
    	for(int j = 0;j<(N_INPUT_1*N_INPUT_2*N_INPUT_3);j++){
    		conv2d_input[j] = TestX[i * (N_INPUT_1*N_INPUT_2*N_INPUT_3) + j];
    	}

    	////############################################

        top_nnet(conv2d_input,layer_output
    	#if(!CV1_ON_CHIP)
    		,w_cv1,b_cv1
    	#endif
    	#if(!CV2_ON_CHIP)
    		,w_cv2,b_cv2
    	#endif
    	#if(!FC1_ON_CHIP)
    		,w_fc1,b_fc1
    	#endif
    	#if(!FC2_ON_CHIP)
    		,w_fc2,b_fc2
    	#endif
    	#if(!FC3_ON_CHIP)
    		,w_fc3,b_fc3
    	#endif
        		);
    	////############################################
    	for(int j = 0;j<OUT_Dense3;j++){
    		Hw_outputs[i][j] = layer_output[j];
    	}
    }
//    nnet::load_outputs_from_txt<float, (OUT_Dense3),1> (ref_Sw0, "ref_Sw0.txt");
    nnet::load_outputs_from_txt<float, Ntest4,(OUT_Dense3)> (ref_Sw, "Ref_base.txt");

    res<float> max_Sw;
    res<result_t> max_Hw;
    for(int t=0;t<Ntest4;t++){
		for(int i = 0; i<OUT_Dense3;i++){
			Hw_out_sample[i] = Hw_outputs[t][i];
			ref_Sw_sample[i] = ref_Sw[t*OUT_Dense3+i];
		}
		max_Sw = max_vec<float,OUT_Dense3>(ref_Sw_sample);
		max_Hw = max_vec<result_t,OUT_Dense3>(Hw_out_sample);
		if(max_Sw.index_max != max_Hw.index_max){
			error++;
			std::cout<<"Sw out = "<< max_Sw.index_max <<'\n';
			std::cout<<"Hw out = "<< max_Hw.index_max <<'\n';
			std::cout<<"False detection in sample "<< t <<'\n';
		}
    }
	std::cout<<"Total number of false detections = "<< error <<'\n';
    error = error/Ntest4;
    printf("<error>%f\n", error);
//    std::cout<<"error = <"<< error <<">\n";
return 0;

}
