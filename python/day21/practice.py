import numpy as np
#1
a = np.arange(1,11)
b= a[a%2==0]
print(b)

#2
c= np.eye(3)
d= np.array([[1,2,3],[4,5,6],[7,8,9]])
e = c @ d
print(e)
#3
f=np.zeros((5,5), dtype=int)
f[0,:]=1
f[-1,:]=1
f[:,0]=1
f[:,-1]=1
print(f)
print((f == 1).sum())

#4
theta = np.pi / 2
R = np.array([[np.cos(theta), -np.sin(theta)],
              [np.sin(theta),  np.cos(theta)]])
p = np.array([2, 1])
print(np.round(R @ p, 3))
print(np.round(R @ R @ p, 3))
print(np.round(R @ R @ R @ p, 3))

#5
g = np.array([[0,0],[1,0],[1,1]])
print(g + np.array([5,5]))
