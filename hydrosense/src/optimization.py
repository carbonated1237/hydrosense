import numpy as np

def gradient_descent(f_grad, x0, lr=0.01, steps=100):
    x = x0

    for _ in range(steps):
        x = x - lr * f_grad(x)

    return x


def minimize_error(pred, actual):
    return np.mean((np.array(pred) - np.array(actual))**2)