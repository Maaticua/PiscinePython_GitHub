from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def ft_invert(array) -> np.ndarray:
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        img = 255 - array
        plt.imshow(img)
        plt.show()
        return img

    except Exception as e:
        raise ValueError(f"Error inverting image: {e}")
        
def ft_red(array) -> np.ndarray:
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        res[:, :, 1] = 0  # Set green channel to 0
        res[:, :, 2] = 0  # Set blue channel to 0
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error extracting red channel: {e}")

def ft_green(array) -> np.ndarray:
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        res[:, :, 0] = 0  # Set red channel to 0
        res[:, :, 2] = 0  # Set blue channel to 0
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error extracting green channel: {e}")

def ft_blue(array) -> np.ndarray:
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        res = array.copy()
        res[:, :, 0] = 0  # Set red channel to 0
        res[:, :, 1] = 0  # Set green channel to 0
        plt.imshow(res)
        plt.show()
        return res
    except Exception as e:
        raise ValueError(f"Error extracting blue channel: {e}")
        
def ft_grey(array) -> np.ndarray:
    if not isinstance(array, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    try:
        img = np.mean(array, axis=2)
        plt.imshow(img)
        plt.show()
        return img
    except Exception as e:
        raise ValueError(f"Error extracting grey channel: {e}")

def main():
    """load img, slice, transpose and display."""
    try:
        img = ft_load("landscape.jpg")

        inverted_img = ft_invert(img)
        red_img = ft_red(img)
        green_img = ft_green(img)
        blue_img = ft_blue(img)
        grey_img = ft_grey(img)

        print(ft_invert(img))

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
