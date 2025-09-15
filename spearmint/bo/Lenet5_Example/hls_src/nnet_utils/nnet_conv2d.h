namespace nnet {

struct conv2d_config
{
    // Internal data type definitions
    typedef float bias_t;
    typedef float weight_t;
    typedef float accum_t;

    /// activation function
    static const int activation = RELU;
    // Convolutional parameters
    static const unsigned pad_top = 0;
    static const unsigned pad_bottom = 0;
    static const unsigned pad_left = 0;
    static const unsigned pad_right = 0;
    static const unsigned in_height = 10;
    static const unsigned in_width = 10;
    static const unsigned n_chan = 1;
    static const unsigned filt_height = 1;
    static const unsigned filt_width = 1;
    static const unsigned kernel_size = filt_height * filt_width;
    static const unsigned n_filt = 1;
    static const unsigned stride_height = 1;
    static const unsigned stride_width = 1;
    static const unsigned out_height = 10;
    static const unsigned out_width = 10;
    static const bool unroll = true;
    static const unsigned filt_block = 2;
};

template<class data_T, class res_T, typename CONFIG_T>
void conv_2d(
    data_T data[CONFIG_T::in_height*CONFIG_T::in_width*CONFIG_T::n_chan],
    res_T  res[CONFIG_T::out_height*CONFIG_T::out_width*CONFIG_T::n_filt],
    typename CONFIG_T::weight_t weights[CONFIG_T::filt_height * CONFIG_T::filt_width * CONFIG_T::n_chan * CONFIG_T::n_filt],
    typename CONFIG_T::bias_t   biases[CONFIG_T::n_filt]){

	///////// ===================================== our version ======================================================////////////
	res_T tmp[CONFIG_T::n_filt];
	int index_weight[CONFIG_T::filt_block];
	int index_data;
	int index_res[CONFIG_T::filt_block];

if(CONFIG_T::unroll==true){
	#pragma HLS ARRAY_PARTITION variable=index_weight complete dim=1
	#pragma HLS ARRAY_PARTITION variable=index_res complete dim=1
}
//
	int max_in_height,max_in_width;

	Bias_init:for(int bi=0;bi<CONFIG_T::n_filt;bi++){
		tmp[bi] = biases[bi];
	}

    ConvOutHeight:for(int oh = 0; oh < CONFIG_T::out_height; oh++) {
        ConvOutWidth:for(int ow = 0; ow < CONFIG_T::out_width; ow++) {
			ConvFilt:for(int nf=0;nf<CONFIG_T::n_filt;nf+=CONFIG_T::filt_block){
				ConvFiltHeight:for(int fh = 0; fh<CONFIG_T::filt_height; fh++){
					ConvFiltWidth:for(int fw=0;fw<CONFIG_T::filt_width;fw++){
						ConvChan:for(int nc=0; nc<CONFIG_T::n_chan;nc++){
							#pragma HLS PIPELINE
							index_data = (oh + fh) * CONFIG_T::in_width * CONFIG_T::n_chan
										+ (ow + fw) * CONFIG_T::n_chan
										+ nc;
							for(int fbi=0;fbi<CONFIG_T::filt_block;fbi++){
								index_weight[fbi] = (nf + fbi) * CONFIG_T::filt_height * CONFIG_T::filt_width * CONFIG_T::n_chan
											 + fh * CONFIG_T::filt_width * CONFIG_T::n_chan
											 + fw * CONFIG_T::n_chan
											 + nc;
								
								if(nf+fbi<CONFIG_T::n_filt){
									tmp[(nf+ fbi)] = tmp[(nf+ fbi)] + weights[index_weight[fbi]] * data[index_data];
								}
							}
						}
					}
				}
				for(int fbi=0;fbi<CONFIG_T::filt_block;fbi++){
					#pragma HLS UNROLL
					index_res[fbi] =  oh * CONFIG_T::out_width * CONFIG_T::n_filt + ow * CONFIG_T::n_filt + (nf + fbi);

					if (CONFIG_T::activation==RELU){
						res_T zero = 0;
						if(nf+fbi<CONFIG_T::n_filt){
							res[index_res[fbi]] = tmp[(nf + fbi)]>zero?tmp[(nf + fbi)]:zero; // % RELU
						}
					}
					if(nf+fbi<CONFIG_T::n_filt){
						tmp[(nf + fbi)] = biases[(nf + fbi)];
					}
				}
			}
		}
	}


}


}
