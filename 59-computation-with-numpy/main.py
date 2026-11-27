"""Computation with NumPy - course exercises: creation, operations, broadcasting, image arrays."""
import os
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "output"); os.makedirs(OUT, exist_ok=True)

def main():
    print("=== Array creation ===")
    a = np.array([1, 2, 3, 4, 5]); print("1D:", a, a.shape, a.dtype)
    print("zeros:", np.zeros((2, 3))); print("ones:", np.ones((2, 2)))
    print("arange:", np.arange(0, 20, 2))
    print("linspace:", np.linspace(0, 1, 5))
    print("identity:\n", np.eye(3))
    rng = np.random.default_rng(42)
    print("random ints:\n", rng.integers(0, 100, size=(3, 4)))

    print("\n=== Operations ===")
    x = np.array([1, 2, 3]); y = np.array([10, 20, 30])
    print("x + y =", x + y); print("x * y =", x * y)
    print("x ** 2 =", x ** 2); print("sqrt(x) =", np.sqrt(x).round(2))
    m = np.arange(1, 10).reshape(3, 3); print("matrix:\n", m)
    print("sum:", m.sum(), "| row sums:", m.sum(axis=1), "| col means:", m.mean(axis=0))
    print("max:", m.max(), "at", np.unravel_index(m.argmax(), m.shape))
    print("transpose:\n", m.T); print("dot(m, m):\n", m @ m)

    print("\n=== Indexing & slicing ===")
    arr = np.arange(20); print("arr[2:8]:", arr[2:8]); print("arr[::3]:", arr[::3])
    print("arr > 12:", arr[arr > 12])
    grid = np.arange(16).reshape(4, 4); print("grid:\n", grid); print("top-left 2x2:\n", grid[:2, :2])

    print("\n=== Broadcasting ===")
    prices = np.array([[100.0, 200.0, 300.0], [400.0, 500.0, 600.0]])
    discount = np.array([0.9, 0.8, 1.0])  # one factor per column
    print("prices:\n", prices); print("after discount (broadcast):\n", prices * discount)
    col = np.array([[10], [20]]); print("add column vector:\n", prices + col)

    print("\n=== Image as an array ===")
    # Generate a small synthetic image: a red-to-blue gradient with a green band.
    h, wdt = 60, 80
    img = np.zeros((h, wdt, 3), dtype=np.uint8)
    for i in range(wdt):
        img[:, i, 0] = int(255 * i / wdt)        # red increases left -> right
        img[:, i, 2] = int(255 * (1 - i / wdt))  # blue decreases
    img[20:40, :, 1] = 180                        # green horizontal band
    print("image array shape:", img.shape, "dtype:", img.dtype)
    print("pixel [0,0]:", img[0, 0], "| pixel [30,40]:", img[30, 40])
    Image.fromarray(img).save(os.path.join(OUT, "generated_image.png"))
    np.save(os.path.join(OUT, "image_array.npy"), img)
    loaded = np.load(os.path.join(OUT, "image_array.npy"))
    print("saved and reloaded .npy, identical:", np.array_equal(img, loaded))
    grey = loaded.mean(axis=2).astype(np.uint8)
    Image.fromarray(grey, mode="L").save(os.path.join(OUT, "generated_image_grey.png"))
    flipped = loaded[::-1]  # flip vertically by slicing
    Image.fromarray(flipped).save(os.path.join(OUT, "generated_image_flipped.png"))
    print("Saved generated_image.png, generated_image_grey.png, generated_image_flipped.png and image_array.npy to", OUT)

if __name__ == "__main__":
    main()
