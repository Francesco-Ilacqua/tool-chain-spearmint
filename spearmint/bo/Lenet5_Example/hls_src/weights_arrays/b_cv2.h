//Numpy array shape [6]
//Min -0.005911957473
//Max 0.154668018222
//Number of zeros 0

#ifndef B_CV2_H_
#define B_CV2_H_

#ifndef __SYNTHESIS__
	conv2d_bias_cv2_t bt_cv2[N_FILT_cv2];
#else
	conv2d_bias_cv2_t bt_cv2[N_FILT_cv2] = {1};
#endif


#endif
