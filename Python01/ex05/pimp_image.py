from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def ft_invert(array) -> np.ndarray:
    """Invert the colors of the image received."""
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        # Subtract pixel values from 255 to invert colors
        res = 255 - array
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error inverting image: {e}")


def ft_red(array) -> np.ndarray:
    """Apply a red filter to the image received."""
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        # Keep red channel, zero out green and blue
        res[:, :, 1] = res[:, :, 1] * 0
        res[:, :, 2] = res[:, :, 2] * 0
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error applying red filter: {e}")


def ft_green(array) -> np.ndarray:
    """Apply a green filter to the image received."""
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        # Keep green channel, zero out red and blue
        res[:, :, 0] = res[:, :, 0] - res[:, :, 0]
        res[:, :, 2] = res[:, :, 2] - res[:, :, 2]
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error applying green filter: {e}")


def ft_blue(array) -> np.ndarray:
    """Apply a blue filter to the image received."""
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        # Keep blue channel, zero out red and green
        res[:, :, 0] = 0
        res[:, :, 1] = 0
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error applying blue filter: {e}")


def ft_grey(array) -> np.ndarray:
    """Convert the image received to grayscale."""
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        # Compute channel mean and assign to all 3 channels
        grey = np.sum(res, axis=2) / 3
        res[:, :, 0] = grey
        res[:, :, 1] = grey
        res[:, :, 2] = grey
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error converting image to grey: {e}")


def main():
    """Load landscape.jpg and test all color filters."""
    try:
        img = ft_load("landscape.jpg")
        ft_invert(img)
        ft_red(img)
        ft_green(img)
        ft_blue(img)
        ft_grey(img)
        print(ft_invert.__doc__)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
