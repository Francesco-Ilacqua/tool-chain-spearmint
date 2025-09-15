#ifndef NNET_DENSE_LATENCY_H_
#define NNET_DENSE_LATENCY_H_

//#include "nnet_common.h"
//#include "nnet_mult.h"
#include "nnet_helpers.h"
#include "hls_stream.h"
#include <math.h>

namespace nnet {

struct dense_config
{
    // Internal data type definitions
    typedef float bias_t;
    typedef float weight_t;
    typedef float accum_t;

    // Layer Sizes
    static const unsigned n_in = 10;
    static const unsigned n_out = 10;
    static const int activation = RELU;
    static const bool unroll = false;
    static const unsigned unroll_factor = 2;


};

template<class data_T, class res_T, typename CONFIG_T>
void dense(
    data_T    data[CONFIG_T::n_in],
    res_T     res[CONFIG_T::n_out],
    typename CONFIG_T::weight_t  weights[CONFIG_T::n_in*CONFIG_T::n_out],
    typename CONFIG_T::bias_t    biases[CONFIG_T::n_out])
{
    data_T cache;
//    typename CONFIG_T::accum_t mult[CONFIG_T::n_in*CONFIG_T::n_out];
    typename CONFIG_T::accum_t acc[CONFIG_T::n_out];
    if(CONFIG_T::unroll){
    	const int uf1 = CONFIG_T::unroll_factor;
    	if(uf1>CONFIG_T::n_out){
		#pragma HLS ARRAY_PARTITION variable=acc complete dim=1
		}
	else{
		#pragma HLS ARRAY_PARTITION variable=acc cyclic factor=uf1 dim=1	
	}

    }
    typename CONFIG_T::accum_t tmp = 0;


    /// Do the matrix-multiply
    Product2: for(int jj = 0; jj < CONFIG_T::n_out; jj++) {
    	acc[jj] = (typename CONFIG_T::accum_t) biases[jj]; // Initialize accumulator with input biases
    	Product1: for(int ii = 0; ii < CONFIG_T::n_in; ii++) {
    		if(CONFIG_T::unroll){
    			const int uf2 = CONFIG_T::unroll_factor;
				#pragma HLS UNROLL factor= uf2
    		}
			#pragma HLS PIPELINE
			cache = data[ii];
			int index = ii*CONFIG_T::n_out+jj;
			acc[jj] = acc[jj] + cache * weights[index];
		}
    }


    // Cast to "res_t" type
    Result: for(int ires = 0; ires < CONFIG_T::n_out; ires++){
		#pragma HLS PIPELINE
		if (CONFIG_T::activation==RELU){
			typename CONFIG_T::accum_t zero = 0;
			res[ires] = (res_T) (acc[ires]>zero?acc[ires]:zero); ///RELU
		}
		else if(CONFIG_T::activation==SOFTMAX){
			exp_t arg_ex = acc[ires];
			tmp = tmp + hls::exp(arg_ex);
		}
		}
    if(CONFIG_T::activation==SOFTMAX){
    	typename CONFIG_T::accum_t one = 1;
    	typename CONFIG_T::accum_t tmp_inv = one / tmp;
    	for(int ires = 0; ires < CONFIG_T::n_out; ires++){
			#pragma HLS PIPELINE
    		exp_t arg_ex = acc[ires];
    		res[ires] = res_T(hls::exp(arg_ex) * tmp_inv );
    	}
    }
}

}

#endif
