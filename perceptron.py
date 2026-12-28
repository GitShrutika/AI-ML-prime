import torch
import torch.nn as nn
#input
torch.manual_seed(42)
inputs=torch.tensor([1.0,2.0,3.0])#creats multidimentional array
#0D scaler
#1D vector
#2D matrix
#3D tensor
neuron=nn.Linear(in_features=3,out_features=1)
output=neuron(inputs)
output
#verify formula
neuron.weight @ inputs + neuron.bias
neuron.bias
