//Numpy array shape [5, 5, 1, 6]
//Min -0.320441603661
//Max 0.485753804445
//Number of zeros 0

#ifndef W_FC1_H_
#define W_FC1_H_

#ifndef __SYNTHESIS__
	dense_weight_fc1_t wt_fc1[(OUT_HEIGHT_pool2*OUT_WIDTH_pool2*N_FILT_cv2*OUT_Dense1)];
#else
	dense_weight_fc1_t wt_fc1[(OUT_HEIGHT_pool2*OUT_WIDTH_pool2*N_FILT_cv2*OUT_Dense1)]={1};
#endif

#endif
