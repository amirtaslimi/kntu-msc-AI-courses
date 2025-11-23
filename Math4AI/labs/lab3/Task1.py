import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

import matplotlib as mpl

mpl.use('Qt5Agg')

# create a 3 x 2 matrix
A = np.array([[1, 2],
              [3, 4],
              [-2, 1]])

# Generate 200 random column vectors (2D) for the column space
u_col = np.random.randn(2, 200)

# Generate 200 points in the column space of A (3D)
v_col = A @ u_col

# Generate 200 random row vectors (3D) for the row space
u_row = np.random.randn(200, 3)

# Generate 200 points in the row space of A (2D)
v_row = u_row @ A

# Plotting
fig = plt.figure()

# A 1 by 2 subplot grid, subplot 1 (3D column space)
ax1 = fig.add_subplot(1, 2, 1, projection='3d')
ax1.set_title('Column Space')

# Scatter plot for column space
ax1.scatter(v_col[0, :], v_col[1, :], v_col[2, :], color='b')

# A 1 by 2 subplot grid, subplot 2 (2D row space)
ax2 = fig.add_subplot(1, 2, 2)
ax2.set_title('Row Space')

# Scatter plot for row space
ax2.plot(v_row[:, 0], v_row[:, 1], 'ro')

plt.show()

