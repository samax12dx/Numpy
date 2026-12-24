import numpy as np 
#2D
arr=np.array([[1,2],[3,4]])
print(arr)
#مصفوفة بنفس الرقم 
arr2=np.full((2,2),7)
print(arr2)
#ارقام عشرية عشوائية
arr3=np.random.rand(2,2)
print(arr3)
#توليد ارقام صحيحة عشوائية
arr4=np.random.randint(1,10,(2,2))
print(arr4)
#تسلسل رقمي
arr5=np.arange(0,10,2)
print(arr5)
#عدد الابعاد(الصفوف) 
print(arr5.ndim)
#حجم المصفوفة اي عدد العناصر داخلها 
print(arr2.size)