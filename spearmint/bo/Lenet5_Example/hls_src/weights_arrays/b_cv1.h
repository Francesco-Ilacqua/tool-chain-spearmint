//Numpy array shape [6]
//Min -0.005911957473
//Max 0.154668018222
//Number of zeros 0

#ifndef B_CV1_H_
#define B_CV1_H_

//#ifndef __SYNTHESIS__
//conv2d_bias_t b_cv1[6];
#ifndef __SYNTHESIS__
	conv2d_bias_cv1_t bt_cv1[N_FILT_cv1];
#else
	conv2d_bias_cv1_t bt_cv1[N_FILT_cv1] = {1};
#endif


#endif
