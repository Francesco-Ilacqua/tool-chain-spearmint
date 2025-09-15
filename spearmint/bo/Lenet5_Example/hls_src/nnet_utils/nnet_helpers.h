#ifndef NNET_HELPERS_H
#define NNET_HELPERS_H

#ifndef WEIGHTS_DIR
#define WEIGHTS_DIR "../../../../../training_results/weights"
#endif

#ifndef INPUTS_DIR
#define INPUTS_DIR "../../../../../training_results/featuremaps"
#endif

#ifndef OUTPUTS_DIR
#define OUTPUTS_DIR "../../../../../training_results/featuremaps"
#endif

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <algorithm>
#include <map>
#include "hls_stream.h"

namespace nnet {
template<class T, size_t SIZE1, size_t SIZE2>
void load_weights_from_txt(T *w, const char* fname) {

    std::string full_path = std::string(WEIGHTS_DIR) + "/" + std::string(fname);
    std::ifstream infile(full_path.c_str(), std::ios::binary);

    if (infile.fail()) {
        std::cerr << "ERROR: file " << std::string(fname) << " does not exist" << std::endl;
        exit(1);
    }

    std::string line;
    size_t i = 0;
    while(std::getline(infile, line)){
		std::istringstream iss(line);
		std::string token;

		size_t j = 0;
		while(std::getline(iss, token, ',') ) {
			std::istringstream(token) >> w[i*SIZE2 + j];
			j++;
		}
		i++;

		if (SIZE2 != j) {
			std::cerr << "ERROR: Expected " << SIZE2 << " values";
			std::cerr << " but read only " << j << " values" << std::endl;
		}
	}
	if (SIZE1 != i) {
		std::cerr << "ERROR: Expected " << SIZE1 << " values";
		std::cerr << " but read only " << i << " values" << std::endl;
	}
}


template<class T, size_t SIZE1, size_t SIZE2>
void load_inputs_from_txt(T *w, const char* fname) {

    std::string full_path = std::string(INPUTS_DIR) + "/" + std::string(fname);
    std::ifstream infile(full_path.c_str(), std::ios::binary);

    if (infile.fail()) {
        std::cerr << "ERROR: file " << std::string(fname) << " does not exist" << std::endl;
        exit(1);
    }

    std::string line;
    size_t i = 0;
    while(std::getline(infile, line)){
		std::istringstream iss(line);
		std::string token;

		size_t j = 0;
		while(std::getline(iss, token, ',') ) {
			std::istringstream(token) >> w[i*SIZE2 + j];
			j++;
		}
		i++;

		if (SIZE2 != j) {
			std::cerr << "ERROR: Expected " << SIZE2 << " values";
			std::cerr << " but read only " << j << " values" << std::endl;
		}
	}
	if (SIZE1 != i) {
		std::cerr << "ERROR: Expected " << SIZE1 << " values";
		std::cerr << " but read only " << i << " values" << std::endl;
	}
}


template<class T, size_t SIZE1, size_t SIZE2>
void load_outputs_from_txt(T *w, const char* fname) {

    std::string full_path = std::string(OUTPUTS_DIR) + "/" + std::string(fname);
    std::ifstream infile(full_path.c_str(), std::ios::binary);

    if (infile.fail()) {
        std::cerr << "ERROR: file " << std::string(fname) << " does not exist" << std::endl;
        exit(1);
    }

    std::string line;
    size_t i = 0;
    while(std::getline(infile, line)){
		std::istringstream iss(line);
		std::string token;

		size_t j = 0;
		while(std::getline(iss, token, ',') ) {
			std::istringstream(token) >> w[i*SIZE2 + j];
			j++;
		}
		i++;

		if (SIZE2 != j) {
			std::cerr << "ERROR: Expected " << SIZE2 << " values";
			std::cerr << " but read only " << j << " values" << std::endl;
		}
	}
	if (SIZE1 != i) {
		std::cerr << "ERROR: Expected " << SIZE1 << " values";
		std::cerr << " but read only " << i << " values" << std::endl;
	}
}

}
#endif
