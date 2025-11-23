import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.use('Qt5Agg')

# Number of points (n)
n = 11

# Define S1 and S2 shapes
S1 = np.vstack((-np.cos(np.linspace(0, np.pi, n)), -.7 + np.sin(np.linspace(0, np.pi, n)))).T
S2 = np.vstack((np.linspace(-1.2, 1.2, n), np.zeros(n))).T
print(S1)
print("sep")
print(S2)
# Setup the plot
plt.figure()
plt.xlim(-2, 2)
plt.ylim(-2, 2)
plt.axis('equal')

# Animate shape morphing
for alpha in np.linspace(0, 1, 100):  # Change the range here, e.g. try np.linspace(-2, 2, 100)
    S3 = (1 - alpha) * S1 + alpha * S2  # Convex or affine combination of S1 and S2

    plt.cla()  # Clear the current axes
    plt.plot(S1[:, 0], S1[:, 1], 'bo-', label="S1")  # Plot original shape S1
    plt.plot(S2[:, 0], S2[:, 1], 'ro-', label="S2")  # Plot original shape S2
    plt.plot(S3[:, 0], S3[:, 1], 'go-', label=f"alpha = {alpha:.2f}")  # Plot the morphed shape S3

    plt.xlim(-2, 2)
    plt.ylim(-2, 2)
    plt.axis('equal')
    plt.legend()

    plt.draw()  # Redraw the plot
    plt.pause(0.05)  # Pause to create animation effect

plt.show()
