import numpy as np
data =np.array([[1,2,1,3,2,3,1,2,3,2,1,3,1,2,3,2],[85,90,75,95,85,98,70,90,np.nan,80,85,95,65,85,92,np.inf],[3500,4200,2800,5000,3900,6000,3200,4500,5500,4000,4800,5200,3000,3900,5800,4200],[22,25,22,30,27,35,24,28,32,26,29,31,23,27,34,25],[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116]])
print("\n")
shape=np.shape(data)
print(shape)
print("\n")
ndim=data.ndim
print(ndim)
size=data.size
print(size)
type=data.dtype
print(type)

