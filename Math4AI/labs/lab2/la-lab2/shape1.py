import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.use('Qt5Agg')

n = 11

S1 = np.vstack((-np.cos(np.linspace(0,np.pi,n)),
                    -.7+np.sin(np.linspace(0,np.pi,n)))).T


S2 = np.vstack((np.linspace(-1.2,1.2,n),
                    np.zeros(n))).T


print(S1.shape)
print(S2.shape)

s1 = S1.ravel()
s2 = S2.ravel()

a = b = .5

s3 = a * s1 + b * s2
S3 = s3.reshape((n,2))
print(S3)
S3 = a * S1 + b * S2
print(S3)

plt.plot(S1[:,0], S1[:,1], 'bo-')
plt.plot(S2[:,0], S2[:,1], 'ro-')
plt.plot(S3[:,0], S3[:,1], 'ro-')

plt.axis('equal')                   
plt.xlim(-2,2)
plt.ylim(-2,2)
   
plt.show()
