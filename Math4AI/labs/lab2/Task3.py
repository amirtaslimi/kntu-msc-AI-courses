import numpy as np

m,n = 20,10
A = np.random.rand(m,n)
u = np.random.rand(n)

v = np.zeros(m)
l = np.zeros(m)

for i in range(n):
    v += A[:,i] * u[i]


l = A.dot(u)
print(l)
print(v)