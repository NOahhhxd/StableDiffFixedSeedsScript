import random, os, shutil

LENGTH = 512 - 2
LENGTH_SQUARE = 256
out_path = "C:\\Users\\nonoa\\PycharmProjects\\StableDiffScripts\\fixedSeeds\\data"
os.makedirs(out_path, exist_ok=True)
state_space = (LENGTH - LENGTH_SQUARE)**2
NUM_CHARACTERS = len(str(state_space))

SMALL = 50

def split_imgs(path, split_type, count):
    """
    UL UR  <= UP
      M
    LL LR  <= LO
    ^  ^
    |  |
    LE RI

    RA ... Random
    """

    possible_idx = []
    if split_type == 'UL':
        possible_idx += [(i, j) for i in range(0, SMALL) for j in range(0, SMALL)]
        # x idx von 1 bis länge_gesamt/2 - länge_quadrat
        # y idx von 1 bis bereite_gesamt/2 - breite_quadrat
    elif split_type == 'UR':
        possible_idx += [(i, j) for i in range(0,SMALL) for j in  range(LENGTH-LENGTH_SQUARE-SMALL, LENGTH-LENGTH_SQUARE)]
        # x idx von länge_gesamt/2 bis länge_gesamt - länge_quadrat
        # y idx von 1 bis bereite_gesamt/2 - breite_quadrat

    elif split_type == 'LL':
        possible_idx += [(i, j) for i in range(LENGTH-LENGTH_SQUARE-SMALL, LENGTH-LENGTH_SQUARE) for j in range(0, SMALL) ]
        # x idx von länge_gesamt/2 bis länge_gesamt - länge_quadrat
        # y idx von 1 bis bereite_gesamt/2 - breite_quadrat

    elif split_type == 'LR':
        possible_idx += [(i, j) for i in range(LENGTH-LENGTH_SQUARE-SMALL, LENGTH-LENGTH_SQUARE) for j in range(LENGTH-LENGTH_SQUARE-SMALL, LENGTH-LENGTH_SQUARE)]
        # x idx von 1 bis länge_gesamt - länge_quadrat
        # y idx von 1 bis bereite_gesamt/2 - breite_quadrat

    elif split_type == 'M':
        possible_idx += [(i, j) for i in range(LENGTH // 2 - LENGTH_SQUARE//2 - SMALL, LENGTH // 2 - LENGTH_SQUARE//2 + SMALL) for j in
                         range(LENGTH // 2 - LENGTH_SQUARE//2 - SMALL, LENGTH // 2 - LENGTH_SQUARE//2 + SMALL)]
    elif split_type == 'RANDOM':
        possible_idx += [(i, j) for i in range(0, LENGTH-LENGTH_SQUARE) for j in range(0, LENGTH-LENGTH_SQUARE)]
        # x idx von länge_gesamt/4 bis länge_gesamt*3/4
        # y idx von länge_gesamt/4 bis länge_gesamt*3/4
    print(len(possible_idx))
    possible_idx = list(set(possible_idx))
    print(len(possible_idx))
    random.shuffle(possible_idx)
    idx = possible_idx[:count]
    counter = 0
    for i, j in idx:
        file_name = "{}".format(i * (LENGTH - LENGTH_SQUARE ) + j).zfill(NUM_CHARACTERS)+".bmp"
        file_path = os.path.join(path, file_name)
        shutil.copy(file_path, os.path.join(out_path, f"{split_type}_{counter}.bmp"))
        counter += 1
    return idx


path = "C:\\Users\\nonoa\\PycharmProjects\\StableDiffScripts\\data\\"
print(split_imgs(path, 'RANDOM', 10))
"""
print(split_imgs(path, 'UL', 10))
print(split_imgs(path, 'UR', 10))
print(split_imgs(path, 'LL', 10))
print(split_imgs(path, 'LR', 10))
print(split_imgs(path, 'M', 10))
"""