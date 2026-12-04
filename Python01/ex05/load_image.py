from PIL import Image
import numpy as np


def ft_load(path: str, verbose: bool = True) -> np.ndarray:
    """Load an image, print its dimensions and return RGB pixels."""
    if not isinstance(path, str):
        raise TypeError("Path must be a string.")
    if not path.lower().endswith(('.jpg', '.jpeg')):
        raise ValueError(
            "Unsupported file format. "
            "Please provide a .jpg or .jpeg image."
        )
    try:
        with Image.open(path) as pic:
            pic_rgb = pic.convert("RGB")
            pic_array = np.array(pic_rgb)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {path}")
    except Exception as e:
        raise ValueError(f"Error loading image: {e}")

    if verbose:
        print(f"The shape of image is: {pic_array.shape}")
    return pic_array
