import numpy as np

d = 10
m, n = 3, 4
A = np.random.rand(m, d)
B = np.random.rand(n, d)

C = np.zeros((m, n))
D = np.zeros((m, n))
a = np.zeros((m, n))
for i in range(d):
    C += A[:, [i]] @ B[:, [i]].T

for i in range(d):
    D += np.outer(A[:, i], B[:, i])

a = A.dot(B.T)
print(a)
print(D)
print(C)