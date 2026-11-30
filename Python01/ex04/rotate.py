from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def ft_transpose(array: np.ndarray) -> np.ndarray:
    """manualy transpose a 2D array"""
    rows, cols = array.shape
    transposed = [[array[j][i] for j in range(rows)] for i in range(cols)]
    return np.array(transposed)


def main():
    """load img, slice, transpose and display."""
    try:
        img = ft_load("animal.jpeg", verbose=False)
        zoom_img = img[200:600, 400:800, 0:1]

        print(f"The shape of image is: {zoom_img.shape}")
        print(zoom_img)

        zoom_2d = zoom_img[:, :, 0]
        rotated_img = ft_transpose(zoom_2d)

        print(f"New shape after Transpose: {rotated_img.shape}")
        print(rotated_img)

        plt.imshow(rotated_img, cmap="gray")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
