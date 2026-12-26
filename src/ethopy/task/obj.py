"""Ethopy task for offscreen capture """

import numpy as np

from ethopy.behaviors.head_fixed import HeadFixed
from ethopy.experiments.passive import Experiment
from ethopy.stimuli.panda import Panda

panda_obj = Panda()
# panda_obj.record(format="png")

exp = Experiment()
exp.setup(logger, HeadFixed, {"setup_conf_idx": 0})

sel_objects = np.arange(100, 117,1)
conditions = []

np.random.seed(0)
for the_obj in sel_objects:
    key = {
        "obj_id": the_obj,
        "obj_dur": 10,
        "obj_pos_x": 0,
        "obj_mag": 0.5,
        "obj_rot": 0,
        "obj_tilt": 0,
        "obj_yaw": 0,
        "obj_animation": [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1],
        "trial_selection": "fixed",
        "intertrial_duration": 0,
        "difficulty": 0,
    }
    conditions += exp.make_conditions(stim_class=panda_obj, conditions=key)

print(f"Number of conditions: {len(conditions)}")
exp.push_conditions(conditions)
exp.start()