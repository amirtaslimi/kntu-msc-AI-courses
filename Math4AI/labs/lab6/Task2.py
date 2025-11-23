import torch
import numpy as np

# Define function
def f(x, A):
    g = torch.matmul(x.T, torch.matmul(A, x))
    return torch.sin(g) * torch.exp(-g)

# Analytical gradient


def analytical_grad(x, A):
    g = torch.matmul(x.T, torch.matmul(A, x))
    grad_g = 2 * torch.matmul(A, x)
    return (torch.cos(g) - torch.sin(g)) * torch.exp(-g) * grad_g

# Numerical gradient
def numerical_gradient(f, x, A, epsilon=1e-5):
    grad = torch.zeros_like(x)
    for i in range(len(x)):
        x_plus = x.clone()
        x_minus = x.clone()
        x_plus[i] += epsilon
        x_minus[i] -= epsilon
        grad[i] = (f(x_plus, A) - f(x_minus, A)) / (2 * epsilon)
    return grad

# PyTorch autograd
def autograd_gradient(f, x, A):
    x.requires_grad_(True)
    result = f(x, A)
    result.backward()
    return x.grad

# Parameters
size = 1000
A = torch.randn(size, size)
A = (A + A.T) / 2  # Make A symmetric
x = torch.randn(size)
A = A / torch.norm(A)
x = x / torch.norm(x)

g = torch.matmul(x.T, torch.matmul(A, x))
print("g(x):", g.item())

# Compute gradients
analytical_grad_result = analytical_grad(x, A)
numerical_grad = numerical_gradient(lambda x_, A_: f(x_, A_), x, A)
autograd_grad = autograd_gradient(f, x, A)

# Print results
print("Analytical Gradient (first 5 elements):", analytical_grad_result[:5])
print("Numerical Gradient (first 5 elements):", numerical_grad[:5])
print("PyTorch Autograd Gradient (first 5 elements):", autograd_grad[:5])

# Comparison
print("\nMax difference between Analytical and Numerical:", torch.max(torch.abs(analytical_grad_result - numerical_grad)))
print("Max difference between Analytical and Autograd:", torch.max(torch.abs(analytical_grad_result - autograd_grad)))



# g(x): 8.388981223106384e-05
# Analytical Gradient (first 5 elements): tensor([ 0.0004, -0.0017, -0.0040,  0.0003, -0.0017])
# Numerical Gradient (first 5 elements): tensor([ 0.0004, -0.0017, -0.0040,  0.0003, -0.0017])
# PyTorch Autograd Gradient (first 5 elements): tensor([ 0.0004, -0.0017, -0.0040,  0.0003, -0.0017])
#
# Max difference between Analytical and Numerical: tensor(2.2125e-05)
# Max difference between Analytical and Autograd: tensor(4.1910e-09)