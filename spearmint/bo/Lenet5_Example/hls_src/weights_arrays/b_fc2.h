//Numpy array shape [6]
//Min -0.005911957473
//Max 0.154668018222
//Number of zeros 0

#ifndef B_FC2_H_
#define B_FC2_H_

#ifndef __SYNTHESIS__
	dense_bias_fc2_t bt_fc2[OUT_Dense2];
#else
	dense_bias_fc2_t bt_fc2[OUT_Dense2] = {1};
#endif

#endif
