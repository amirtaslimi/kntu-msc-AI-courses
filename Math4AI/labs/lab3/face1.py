import matplotlib.pyplot as plt
import numpy as np

from face_data import Face1, edges
import matplotlib as mpl

mpl.use('Qt5Agg')
def plot_face(plt,X,edges,color='b'):
    "plots a face"
    plt.plot(X[:,0], X[:,1], 'o', color=color)

    for i,j in edges:
        xi,yi = X[i]
        xj,yj = X[j]
        
        plt.plot((xi,xj), (yi,yj), '-', color=color)
        
        plt.axis('square')
        plt.xlim(-100,100)
        plt.ylim(-100,100)

print(Face1)
th = np.pi/6
A = np.array([[np.cos(th), np.sin(th)],
              [-np.sin(th), np.cos(th)]])
        
X = A @ Face1.T
        
plot_face(plt, X.T, edges, color='b')
plt.show()



