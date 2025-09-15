import sys
sys.path.append('../pkgs')
import params
import numpy as np

weights_conv = {}
bias_conv = {}
weights_fc = {}
bias_fc = {}

size_weights_Conv1 = np.zeros((params.KernelSizeConv1,params.KernelSizeConv1,params.In_channels,params.NumFiltConv1))
size_weights_Conv2 = np.zeros((params.KernelSizeConv2,params.KernelSizeConv2,params.NumFiltConv1,params.NumFiltConv2))
size_weights_fc1 = np.zeros((params.KernelSizeConv2*params.KernelSizeConv2*params.NumFiltConv2,params.fc1))
size_weights_fc2 = np.zeros((params.fc1,params.fc2))
size_weights_fc3 = np.zeros((params.fc2,params.Num_class))

size_weights_Conv = [size_weights_Conv1,size_weights_Conv2]
size_bias_conv = [params.NumFiltConv1,params.NumFiltConv2]

size_weights_fc = [size_weights_fc1,size_weights_fc2,size_weights_fc3]
size_bias_fc = [params.fc1,params.fc2,params.Num_class]

for i in range(len(params.Conv_layers)):
    weights_conv[i] = size_weights_Conv[i]
    bias_conv[i] = size_bias_conv[i]
for i in range(len(params.FC_layers)):
    weights_fc[i] = size_weights_fc[i]
    bias_fc[i] = size_bias_fc[i]

