import numpy as np

data = np.array([
    [1, 85, 3500, 22, 101],
    [2, 90, 4200, 25, 102],
    [1, 75, 2800, 22, 103],
    [3, 95, 5000, 30, 104],
    [2, 85, 3900, 27, 105],
    [3, 98, 6000, 35, 106],
    [1, 70, 3200, 24, 107],
    [2, 90, 4500, 28, 108],
    [3, np.nan, 5500, 32, 109],
    [2, 80, 4000, 26, 110],
    [1, 85, 4800, 29, 111],
    [3, 95, 5200, 31, 112],
    [1, 65, 3000, 23, 113],
    [2, 85, 3900, 27, 114],
    [3, 92, 5800, 34, 115],
    [2, 89, 4200, np.inf, 116]
]) 
print(np.sum(data[:,2]))
print(np.mean(data[:,2]))
print(np.max(data[:,2]))
print(np.min(data[:,2]))
print(np.std(data[:,2]))
a=data[:, 3]
a=a[~np.isinf(a) ] 
print(a)
print(np.nanmax(data[:,1]))
print(np.nanmin(data[:,1]))
arr1=np.array([1,2,3,4])
arr2=np.array([5,6,7,8])
print(np.concatenate((arr1, arr2)) )
print((arr1*arr2))
print(arr1**2)

