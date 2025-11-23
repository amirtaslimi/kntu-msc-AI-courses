import numpy as np

d = 10
m, n = 3, 4
A = np.random.rand(m, d)
B = np.random.rand(n, d)

C = np.zeros((m, n))
D = np.zeros((m, n))
for i in range(m):
    for j in range(n):
        C[i, j] = np.sum(A[i] * B[j])

for i in range(m):
    for j in range(n):
        D[i, j] = np.inner(A[i], B[j])


d = A.dot(B.T)

print(D)
print(C)
print(d)