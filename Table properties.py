import numpy as np
data =np.array([[1,85,3500,22,101],[2,90,4200,25,102],[1,75,2800,22,103],[3,95,5000,30,104],[2,85,3900,27,105],[3,98,6000,35,106],[1,70,3200,24,107],[2,90,4500,28,108],[3,np.nan,5500,32,109],[2,80,4000,26,110],[1,85,4800,29,111],[3,95,5200,31,112],[1,65,3000,23,113],[2,85,3900,27,114],[3,92,5800,34,115],[2,np.inf,4200,25,116]])
print(data)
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

