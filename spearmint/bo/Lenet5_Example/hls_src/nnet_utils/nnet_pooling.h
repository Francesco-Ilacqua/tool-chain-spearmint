#ifndef NNET_POOLING_H_
#define NNET_POOLING_H_

#include <iostream>
#include "nnet_helpers.h"

namespace nnet{

struct max_pooling_config{
  // IO size
  static const unsigned n_in = 10;
  static const unsigned pool_width = 2;
  static const unsigned n_out = n_in / pool_width;
  static const unsigned pad_left = 0;
  static const unsigned pad_right = 0;
};

template<typename T, int N>
T pool_op(T x[N]){ /// pool operation = max
  T y = x[0];
  for(int i = 1; i < N; i++){
    y = x[i] > y ? x[i] : y;
  }
  return y;
}

template<class data_T, class res_T, typename CONFIG_T>
void max_pooling(data_T data[CONFIG_T::in_height * CONFIG_T::in_width * CONFIG_T::n_filt],
               res_T res[CONFIG_T::out_height * CONFIG_T::out_width * CONFIG_T::n_filt]){

	  // Add any necessary padding
	  unsigned padded_height = CONFIG_T::in_height + CONFIG_T::pad_top + CONFIG_T::pad_bottom;
	  unsigned padded_width = CONFIG_T::in_width + CONFIG_T::pad_left + CONFIG_T::pad_right;
	  if (CONFIG_T::pad_top == 0 && CONFIG_T::pad_bottom == 0 && CONFIG_T::pad_left == 0 && CONFIG_T::pad_right == 0) {
	    padded_height -= padded_height - (padded_height / CONFIG_T::stride_height * CONFIG_T::stride_height);
	    padded_width -= padded_width - (padded_width / CONFIG_T::stride_width * CONFIG_T::stride_width);
	  }

	  for(int ff = 0; ff < CONFIG_T::n_filt; ff++){
		  // Loop over input image y in steps of stride
		  for(int ii = 0; ii < padded_height; ii += CONFIG_T::stride_height){
			  // Loop over input image x in steps of stride
			  for(int jj = 0; jj < padded_width; jj += CONFIG_T::stride_width){
				  data_T pool[CONFIG_T::pool_height * CONFIG_T::pool_width];
	        // Keep track of number of pixels in image vs padding region
	        unsigned img_overlap = 0;
				  // Loop over pool window y
				  for(int kk = 0; kk < CONFIG_T::stride_height; kk++){
					  // Loop over pool window x
					  for(int ll = 0; ll < CONFIG_T::stride_width; ll++){
							#pragma HLS PIPELINE
							if(ii+kk < CONFIG_T::pad_top || ii+kk >= (padded_height - CONFIG_T::pad_bottom) || jj+ll < CONFIG_T::pad_left || jj+ll >= (padded_width - CONFIG_T::pad_right)){
							  // Add padding
							//	              pool[kk * CONFIG_T::stride_width + ll] = pad_val<data_T, CONFIG_T::pool_op>();
							}else{
									  pool[kk * CONFIG_T::stride_width + ll] = data[(ii + kk) * CONFIG_T::in_width * CONFIG_T::n_filt + (jj + ll) * CONFIG_T::n_filt + ff];
							  img_overlap++;
							}
					  }
				  }
				  // do the pooling
				  res[(ii/CONFIG_T::stride_height) * CONFIG_T::out_width * CONFIG_T::n_filt + (jj/CONFIG_T::stride_width)* CONFIG_T::n_filt + ff] =
						  pool_op<data_T, CONFIG_T::pool_height*CONFIG_T::pool_width>(pool);
			  }
		  }
	  }

}

}

#endif
