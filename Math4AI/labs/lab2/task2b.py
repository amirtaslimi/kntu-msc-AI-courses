import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import minimize
import matplotlib as mpl
mpl.use('Qt5Agg')

from face_data import Face1, Face2, Face3, TargetFace1, TargetFace2, edges

def plot_face(plt,X,edges,color='b'):
    "plots a face"
    
    plt.plot(X[:,0], X[:,1], 'o', color=color)

    i,j = edges[0]  # edge from node i to node j
    xi = X[i,0]
    yi = X[i,1]

    xj = X[j,0]
    yj = X[j,1]
        
    # draw a line between X[i] and X[j]
    plt.plot((xi,xj), (yi,yj), '-', color=color)

    plt.axis('square')
    plt.xlim(-100,100)
    plt.ylim(-100,100)
    

# guess for target 2
# a = 1/3.
# b = 4/9.
# c = 5/12.

# guess for target 2
# a = 3/10.
# b = 1.7/3.
# c = 1/3.


# guess for target 1
a = 1/3.
b = 1/3.
c = 1/3.

def morph_faces(a, b, c):
    """Morph the faces based on weights a, b, c."""
    return a * Face1 + b * Face2 + c * Face3

def objective(weights):
    a, b, c = weights
    F = morph_faces(a, b, c)
    # Calculate the distance between the morphed face F and the target face
    return np.sum((F - TargetFace1) ** 2)

# Initial guess for a, b, c
initial_guess = [1/3., 1/3., 1/3.]
bounds = [(0, 1), (0, 1), (0, 1)]  # Weights should be between 0 and 1

# Optimization to minimize the objective function
result = minimize(objective, initial_guess, bounds=bounds)

# Get the optimized coefficients
optimized_a, optimized_b, optimized_c = result.x

F = morph_faces(optimized_a, optimized_b, optimized_c)

plot_face(plt, TargetFace1, edges, color='r')
# plot_face(plt, TargetFace2, edges, color='b')

plot_face(plt, F, edges, color='g')
print(result.x)

plt.show()





    
    

