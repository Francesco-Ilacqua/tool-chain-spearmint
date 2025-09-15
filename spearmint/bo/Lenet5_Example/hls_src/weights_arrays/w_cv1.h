//Numpy array shape [5, 5, 1, 6]
//Min -0.320441603661
//Max 0.485753804445
//Number of zeros 0

#ifndef W_cv1_H_
#define W_cv1_H_

#ifndef __SYNTHESIS__
	conv2d_weight_cv1_t wt_cv1[(KERNEL_SIZE_CV1*KERNEL_SIZE_CV1*N_FILT_cv1)];
#else
	conv2d_weight_cv1_t wt_cv1[(KERNEL_SIZE_CV1*KERNEL_SIZE_CV1*N_FILT_cv1)] = {1};
#endif

#endif
