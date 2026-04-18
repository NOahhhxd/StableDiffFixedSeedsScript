import numpy as np
from PIL import Image
import os

IMG_SHAPE = 512
SQUARE_SHAPE = 256
BACKGROUND_VALUE = 255
SQUARE_VALUE = 127


well_def_rect = np.ones((SQUARE_SHAPE, SQUARE_SHAPE), np.uint8) * SQUARE_VALUE

state_space = (IMG_SHAPE - SQUARE_SHAPE - 2) * (IMG_SHAPE - SQUARE_SHAPE - 2)
NUM_CHARACTERS = len(str(state_space))

data_dir = os.path.join("C:\\Users\\nonoa\\PycharmProjects\\StableDiffScripts\\", "data/")


os.makedirs(data_dir, exist_ok=True)


for i in range(1, IMG_SHAPE - SQUARE_SHAPE - 1):
    for j in range(1, IMG_SHAPE - SQUARE_SHAPE - 1):
        img = np.ones((IMG_SHAPE, IMG_SHAPE), np.uint8) * BACKGROUND_VALUE
        img[i:i + SQUARE_SHAPE, j:j + SQUARE_SHAPE] = well_def_rect
        file_number = (i - 1) * (IMG_SHAPE - SQUARE_SHAPE - 2) + (j - 1)
        filename = "{}".format(file_number).zfill(NUM_CHARACTERS)
        Image.fromarray(img).save(os.path.join(data_dir, "{}.bmp".format(filename)))
