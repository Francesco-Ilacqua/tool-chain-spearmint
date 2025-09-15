//Numpy array shape [6]
//Min -0.005911957473
//Max 0.154668018222
//Number of zeros 0

#ifndef B_FC1_H_
#define B_FC1_H_

#ifndef __SYNTHESIS__
	dense_bias_fc1_t bt_fc1[OUT_Dense1];
#else
	dense_bias_fc1_t bt_fc1[OUT_Dense1] = {1};
#endif

#endif
