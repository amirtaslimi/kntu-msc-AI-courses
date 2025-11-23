import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
mpl.use('Qt5Agg')

from face_data import Face1, Face2, Face3, edges

def morph_faces(face1, face2, edges, alpha):
    """Interpolate between two faces based on alpha."""
    return (1 - alpha) * face1 + alpha * face2

def plot_face(plt,X,edges,color='b'):
    "plots a face"

    plt.plot(X[:,0], X[:,1], 'o', color=color)

    # Draw all edges
    for edge in edges:
        i, j = edge  # Get the indices of the points for the edge
        xi = X[i, 0]
        yi = X[i, 1]
        xj = X[j, 0]
        yj = X[j, 1]

        # Draw a line between points i and j
        plt.plot((xi, xj), (yi, yj), '-', color=color)



fig, ax = plt.subplots()
ax.set_xlim(-100, 100)
ax.set_ylim(-100, 100)
ax.axis('square')

# Morphing process
for alpha in np.linspace(0, 1, 100):
    ax.cla()  # Clear the axes
    ax.set_xlim(-100, 100)
    ax.set_ylim(-100, 100)
    ax.axis('square')

    # Interpolate between the two faces
    morphed_face = morph_faces(Face2, Face3, edges, alpha)

    # Plot the morphed face
    plot_face(ax, morphed_face, edges, color='b')

    plt.pause(0.05)  # Pause for a short time to visualize

plt.show()



    
    

