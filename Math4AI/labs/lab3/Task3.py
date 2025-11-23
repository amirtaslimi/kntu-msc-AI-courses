import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

import matplotlib as mpl

mpl.use('Qt5Agg')


# Define the matrices
A = np.array([[1, 2, 1],
              [2, -1, -1],
              [-1, 1, -2]])

B = np.array([[1, 2, -3],
              [3, 1, 1],
              [2, 1, 0]])

C = np.array([[1, 2, -3],
              [3, 6, -9],
              [-2, -4, 6]])

matrices = [A, B, C]
matrix_labels = ['Matrix A', 'Matrix B', 'Matrix C']


# Function to generate random vectors and calculate row/column space
def plot_spaces(matrix, ax_row, ax_col, color_row, color_col):
    # Generate random column vectors for column space
    u_col = np.random.randn(3, 200)
    v_col = matrix @ u_col

    # Generate random row vectors for row space
    u_row = np.random.randn(200, 3)
    v_row = u_row @ matrix

    # Plot column space in 3D
    ax_col.scatter(v_col[0, :], v_col[1, :], v_col[2, :], color=color_col)
    ax_col.view_init(30, 120)  # Rotate the view for better visibility

    # Plot row space in 3D
    ax_row.scatter(v_row[:, 0], v_row[:, 1], v_row[:, 2], color=color_row)
    ax_row.view_init(30, 120)  # Rotate the view for better visibility


# Create the 2x3 subplot
fig = plt.figure(figsize=(15, 10))

for i, matrix in enumerate(matrices):
    # Row space plot (first row)
    ax_row = fig.add_subplot(2, 3, i + 1, projection='3d')
    ax_row.set_title(f'Row Space of {matrix_labels[i]}')

    # Column space plot (second row)
    ax_col = fig.add_subplot(2, 3, i + 4, projection='3d')
    ax_col.set_title(f'Column Space of {matrix_labels[i]}')

    # Plot row and column spaces for each matrix
    plot_spaces(matrix, ax_row, ax_col, 'r', 'b')

plt.tight_layout()
plt.show()



def plot_combined_space(matrix, ax, color_row, color_col):
    # Generate random vectors for column space
    u_col = np.random.randn(3, 200)
    v_col = matrix @ u_col

    # Generate random vectors for row space
    u_row = np.random.randn(200, 3)
    v_row = u_row @ matrix

    # Plot both row space and column space in the same plot
    ax.scatter(v_col[0, :], v_col[1, :], v_col[2, :], color=color_col, label='Column Space')
    ax.scatter(v_row[:, 0], v_row[:, 1], v_row[:, 2], color=color_row, label='Row Space')
    ax.view_init(30, 120)  # Rotate the view
    ax.legend()

# Plot combined spaces for matrix B and C
fig_combined = plt.figure(figsize=(10, 5))

# Combined space plot for matrix A
ax_b = fig_combined.add_subplot(1, 3, 1, projection='3d')
ax_b.set_title('Matrix A: Row & Column Spaces')
plot_combined_space(A, ax_b, 'r', 'b')

# Combined space plot for matrix B
ax_b = fig_combined.add_subplot(1, 3, 2, projection='3d')
ax_b.set_title('Matrix B: Row & Column Spaces')
plot_combined_space(B, ax_b, 'r', 'b')

# Combined space plot for matrix C
ax_c = fig_combined.add_subplot(1, 3, 3, projection='3d')
ax_c.set_title('Matrix C: Row & Column Spaces')
plot_combined_space(C, ax_c, 'r', 'b')

plt.tight_layout()
plt.show()
