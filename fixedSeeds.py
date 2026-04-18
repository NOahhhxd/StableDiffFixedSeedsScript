import numpy as np
import types

from copy import copy
import modules.scripts as scripts

import random

from modules import processing
from modules.processing import Processed

random.seed(42)
fixed_seeds = [random.randint(0,100) for i in range(10)]
embeddings = []

class Script(scripts.Script):
    def title(self):
        return "fixedSeeds"

    def show(self, is_img2img):
        return not is_img2img

    def run(self, p):
        processing.fix_seed(p)
        res = []
        for seed in fixed_seeds:
            pc = copy(p)
            pc.seed = seed
            # prompt anpassen
            for embedding in embeddings:
                pc.hr_prompt = embedding

                # namen anpassen
                pc.outpath_samples += f"_{seed}"
                processed = processing.process_images(pc)
                res.append(processed.images[0])

        processed = Processed(p, res, seed=fixed_seeds[0], all_seeds=fixed_seeds)

        return processed
