# Imports--------------------------
import numpy as np
import matplotlib.pyplot as plt
# ---------------------------------


def test_target_function(x):
    return x**2

def main():
    # Input function
    x = np.linspace(0, 1, 100)
    y_target = test_target_function(x)

    # Visualize
    plt.plot(x, y_target, label="Target function")
    plt.xlabel("Input concentration")
    plt.ylabel("Output concentration")
    plt.legend()
    plt.grid()
    plt.show()
# ---------------------------------


if __name__ == "__main__":
    main()
