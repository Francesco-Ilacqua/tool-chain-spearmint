"""
<Lenet Neural Network High Level Synthesis Lenet>

MIT License

Copyright (c) 2020 Filipe Maciel Lins

Permission is hereby granted, free of charge, to any person obtaining a copy of this software
and associated documentation files (the "Software"), to deal in the Software without restriction,
including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions: The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,INCLUDING
BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
"""

###################
# Import libraries
print("Import libraries")
###################
import sys
sys.path.append('./pkgs')
import params
import nnet_size
import numpy as np
import matplotlib.pyplot as plt

# import pandas as pd
import os

# suppress annoying "missing GPU" warnings and errors.
# comment it when you want to debug your code in depth
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

from math import floor
import tensorflow.python.keras.metrics
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import MaxPooling2D
from tensorflow.keras.layers import Flatten
from tensorflow.keras.layers import Dense
from tensorflow.keras.models import load_model
from tensorflow.keras.callbacks import CSVLogger
from tensorflow.keras.utils import to_categorical

###################
# Set params for training and testing
print("Set params for training and testing")
###################
epochs = 1
Nsamples = params.Ntest

###################
# Load dataset
print("Load dataset")
###################
(X_train, Y_train), (X_test, Y_test) = mnist.load_data()
X_train = X_train.astype("float32")
X_test = X_test.astype("float32")
print(len(X_train))
print(len(X_test))

# Reshape the training and test set
X_train = X_train.reshape(X_train.shape[0], 28, 28, 1) / 255.0
X_test = X_test.reshape(X_test.shape[0], 28, 28, 1) / 255.0

# One-hot encoding the labels
Y_train = to_categorical(Y_train)
Y_test = to_categorical(Y_test)

###################
# Dateset preprocessing
print("Dateset preprocessing")
###################
# Padding the images by 2 pixels since in the paper input images were 32x32
X_train = np.pad(X_train, ((0, 0), (2, 2), (2, 2), (0, 0)), "constant")
X_test = np.pad(X_test, ((0, 0), (2, 2), (2, 2), (0, 0)), "constant")

# Standardization
mean_px = X_train.mean().astype(np.float32)
std_px = X_train.std().astype(np.float32)
X_train = (X_train - mean_px) / (std_px)

###################
# Create model
print("Create model")
###################
# if (os.path.exists('model2.h5')):
#     model = load_model('model2.h5')
#     log_data = pd.read_csv('training.log', sep=',', engine='python')
#     train_acc = log_data['accuracy'][9]
#     print('training accuracy =', train_acc)
# else:

# Create LneNet5 model
model = Sequential()

# Layer 1
# Conv Layer 1
model.add(
    Conv2D(
        filters=params.NumFiltConv1,
        kernel_size=params.KernelSizeConv1,
        strides=params.StridesConv1,
        activation="relu",
        input_shape=(32, 32, 1),
    )
)
# Pooling layer 1
model.add(MaxPooling2D(pool_size=params.Pool1_size, strides=params.Pool1_strides))

# Layer 2
# Conv Layer 2
model.add(
    Conv2D(
        filters=params.NumFiltConv2,
        kernel_size=params.KernelSizeConv2,
        strides=params.StridesConv2,
        activation="relu",
        input_shape=(
            params.Pool1_output_size,
            params.Pool1_output_size,
            params.NumFiltConv1,
        ),
    )
)
# Pooling Layer 2
model.add(MaxPooling2D(pool_size=params.Pool2_size, strides=params.Pool2_strides))
# Flatten
model.add(Flatten())

# Layer 4
# Fully connected layer 2
model.add(Dense(units=params.fc1, activation="relu"))

# Layer 5
# Fully connected layer 3
model.add(Dense(units=params.fc2, activation="relu"))

# Layer 6
# Output Layer
model.add(Dense(units=10, activation="softmax"))


history = model.compile(
    optimizer="SGD", loss="categorical_crossentropy", metrics=["accuracy"]
)

model.summary()

###################
# Train model
print("Train model")
###################
csv_logger = CSVLogger("training.log", separator=",", append=False)
history = model.fit(
    X_train, Y_train, batch_size=64, epochs=epochs, callbacks=[csv_logger]
)

#model.save("model2.h5")

train_acc = history.history["accuracy"][epochs - 1]
print("training accuracy =", train_acc)

###################
# Test model
print("Test model")
###################
y_pred = model.predict(X_test)
from sklearn.metrics import accuracy_score

test_acc = accuracy_score(
    np.argmax(Y_test[0:Nsamples], axis=1), np.argmax(y_pred[0:Nsamples], axis=1)
)
print("test accuracy =", test_acc)

###################
# Write feature maps to files
print("Write feature maps to files")
###################
Nq = int(Nsamples / 4)
os.makedirs("training_results", exist_ok=True)
os.chdir("training_results")

model.save("model.h5")

os.makedirs("featuremaps", exist_ok=True)
os.chdir("featuremaps")
X_test_new = X_test.reshape(10000, 32 * 32)
X_test_samples = X_test_new[0:Nsamples]  ### Total
X_test_samples1 = X_test_new[0:Nq]  ### Portion1
X_test_samples2 = X_test_new[Nq : int(2 * Nq)]  ### Portion2
X_test_samples3 = X_test_new[int(2 * Nq) : int(3 * Nq)]  ### Portion3
X_test_samples4 = X_test_new[int(3 * Nq) : Nsamples]  ### Portion4

y_pred_samples = y_pred[0:Nsamples]  ### Total
y_pred_samples1 = y_pred[0:Nq]  ### Portion1
y_pred_samples2 = y_pred[Nq : int(2 * Nq)]  ### Portion2
y_pred_samples3 = y_pred[int(2 * Nq) : int(3 * Nq)]  ### Portion3
y_pred_samples4 = y_pred[int(3 * Nq) : Nsamples]  ### Portion4

y_ref_samples = Y_test[0:Nsamples]  ### Total
y_ref_samples1 = Y_test[0:Nq]  ### Portion1
y_ref_samples2 = Y_test[Nq : int(2 * Nq)]  ### Portion2
y_ref_samples3 = Y_test[int(2 * Nq) : int(3 * Nq)]  ### Portion3
y_ref_samples4 = Y_test[int(3 * Nq) : Nsamples]  ### Portion4

np.savetxt("TestX.txt", X_test_samples, fmt="%f", delimiter=", ")
np.savetxt("TestX1.txt", X_test_samples1, fmt="%f", delimiter=", ")
np.savetxt("TestX2.txt", X_test_samples2, fmt="%f", delimiter=", ")
np.savetxt("TestX3.txt", X_test_samples3, fmt="%f", delimiter=", ")
np.savetxt("TestX4.txt", X_test_samples4, fmt="%f", delimiter=", ")

np.savetxt("Ref_Sw.txt", y_pred_samples, fmt="%f", delimiter=", ")
np.savetxt("Ref_Sw1.txt", y_pred_samples1, fmt="%f", delimiter=", ")
np.savetxt("Ref_Sw2.txt", y_pred_samples2, fmt="%f", delimiter=", ")
np.savetxt("Ref_Sw3.txt", y_pred_samples3, fmt="%f", delimiter=", ")
np.savetxt("Ref_Sw4.txt", y_pred_samples4, fmt="%f", delimiter=", ")

np.savetxt("Ref_base.txt", y_ref_samples, fmt="%f", delimiter=", ")
np.savetxt("Ref_base1.txt", y_ref_samples1, fmt="%f", delimiter=", ")
np.savetxt("Ref_base2.txt", y_ref_samples2, fmt="%f", delimiter=", ")
np.savetxt("Ref_base3.txt", y_ref_samples3, fmt="%f", delimiter=", ")
np.savetxt("Ref_base4.txt", y_ref_samples4, fmt="%f", delimiter=", ")

# np.savetxt("TestX0.txt",X_test_samples[0],fmt='%f',delimiter=', ')
# np.savetxt("TestY0.txt",Y_test[0],fmt='%f',delimiter=', ')

# np.savetxt("Ref_Sw0.txt",y_pred_samples[0],fmt='%f',delimiter=', ')
file = open("Accuracy.txt", "w")
Train_error = 1 - train_acc
Test_error = 1 - test_acc
file.write("<Train_error>%f\n" % Train_error)
file.write("<Test_error>%f\n" % Test_error)
file.close()
os.chdir("../")

###################
# extract weights and biases
print("Extract weights and biases")
###################

for i in range(len(params.Conv_layers)):
    nnet_size.weights_conv[i] = model.layers[params.Conv_layers[i]].get_weights()[0]
    nnet_size.bias_conv[i] = model.layers[params.Conv_layers[i]].get_weights()[1]
for i in range(len(params.FC_layers)):
    nnet_size.weights_fc[i] = model.layers[params.FC_layers[i]].get_weights()[0]
    nnet_size.bias_fc[i] = model.layers[params.FC_layers[i]].get_weights()[1]

###################
# Print size of weights and biases
print("Print size of weights and biases")
###################
print(nnet_size.weights_conv[0].shape)
print(nnet_size.weights_conv[1].shape)
print(nnet_size.weights_fc[0].shape)
print(nnet_size.weights_fc[1].shape)
print(nnet_size.weights_fc[2].shape)
print(len(nnet_size.bias_conv[0]))
print(len(nnet_size.bias_conv[1]))
print(len(nnet_size.bias_fc[0]))
print(len(nnet_size.bias_fc[1]))
print(len(nnet_size.bias_fc[2]))

###################
# Save weights and biases
print("Save weights and biases")
###################
w_conv1 = nnet_size.weights_conv[0].reshape(
    params.KernelSizeConv1 * params.KernelSizeConv1 * params.In_channels,
    params.NumFiltConv1,
)
w_conv1 = np.array(w_conv1)
w_conv1 = w_conv1.transpose()
w_conv2 = nnet_size.weights_conv[1].reshape(
    params.KernelSizeConv2 * params.KernelSizeConv2 * params.NumFiltConv1,
    params.NumFiltConv2,
)
w_conv2 = np.array(w_conv2)
w_conv2 = w_conv2.transpose()
w_fc1 = nnet_size.weights_fc[0]
w_fc2 = nnet_size.weights_fc[1]
w_fc3 = nnet_size.weights_fc[2]

b_conv1 = nnet_size.bias_conv[0]
b_conv2 = nnet_size.bias_conv[1]
b_fc1 = nnet_size.bias_fc[0]
b_fc2 = nnet_size.bias_fc[1]
b_fc3 = nnet_size.bias_fc[2]
outdir = "weights"
os.makedirs(outdir, exist_ok=True)
os.chdir(outdir)
np.savetxt("w_cv1.txt", w_conv1, fmt="%f", delimiter=", ")
np.savetxt("w_cv2.txt", w_conv2, fmt="%f", delimiter=", ")
np.savetxt("w_fc1.txt", w_fc1, fmt="%f", delimiter=", ")
np.savetxt("w_fc2.txt", w_fc2, fmt="%f", delimiter=", ")
np.savetxt("w_fc3.txt", w_fc3, fmt="%f", delimiter=", ")
np.savetxt("b_cv1.txt", b_conv1, fmt="%f", delimiter=", ")
np.savetxt("b_cv2.txt", b_conv2, fmt="%f", delimiter=", ")
np.savetxt("b_fc1.txt", b_fc1, fmt="%f", delimiter=", ")
np.savetxt("b_fc2.txt", b_fc2, fmt="%f", delimiter=", ")
np.savetxt("b_fc3.txt", b_fc3, fmt="%f", delimiter=", ")
os.chdir("../")
os.chdir("../")
