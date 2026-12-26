# Obejcts experiment with BCM stimuli
import numpy as np
import random
from ethopy.experiments.passive import *
from ethopy.stimuli.movies import *
from ethopy.behaviors.head_fixed import *
from ethopy.stimuli.dot import *
stim = dj.create_virtual_module('stimuli.py', 'lab_stimuli')

# define session parameters
session_params = {
    'trial_selection'       : 'fixed',
    'setup_conf_idx'        : 0,
    'max_res'               : 1000,
}

exp = Experiment()
#exp.setup(logger, Behavior, session_params)
exp.setup(logger, HeadFixed, session_params)
block = exp.Block(difficulty=1, next_up=1, next_down=1, trial_selection='fixed', metric='dprime', stair_up=1, stair_down=0.5)



#define params that are same across trials
rng = np.random.default_rng(seed=0)

# DOTS  ### 1170 trials in total (7-8min) 
key = {
    'bg_level'              : [[1, 1, 1]],
    'dot_level'             : [[0, 0, 0]],
    'dot_x'                 : list(np.array(range(-450, 451, 75))/1000),
    'dot_y'                 : list(np.array(range(-300, 301, 75))/1000),
    'dot_xsize'             : .075,
    'dot_ysize'             : .075,
    'dot_shape'             : 'rect',
    'dot_time'              : .01,
}
repeat_n = 1
dot_conditions = []
dot = Dot()
dot.photodiode = False
dot.rec_fliptimes = False
block = exp.Block(difficulty=1, next_up=1, next_down=1, trial_selection='fixed', metric='dprime', stair_up=1, stair_down=0.5)

for rep in range(0, repeat_n):
    dot_conditions += exp.make_conditions(stim_class=dot, conditions={**block.dict(), **key})
random.seed(0)
random.shuffle(dot_conditions) # randomize conditions



obj_conditions = []
# define movies (oracle) conditions
movies = ['obj1v6','obj2v6','obj3v6','obj4v6'] #(stim.Movie() & 'movie_class = "object3d"').fetch('movie_name')
clips = np.arange(1,181) ## clips 1-180
key = {
    'skip_time'          : [0],
    'movie_duration'     : 5000,
    'static_frame'       : False,
    'intertrial_duration': 0,
}

# for the repeated clips
rep_clips = [7, 44, 83, 122, 167] #random generated clip numbers in the range 1-180
repeat_num = 10 # number of repeats

for mov in movies:
    for clp in clips:
        if clp in rep_clips:
            for irep in range(0, repeat_num):
                obj_conditions += exp.make_conditions(stim_class=Movies(), conditions={**key,**block.dict(), 'movie_name': mov, 'clip_number': clp})
        else:
            obj_conditions += exp.make_conditions(stim_class=Movies(), conditions={**key,**block.dict(), 'movie_name': mov, 'clip_number': clp})
            

obj_conditions = list(rng.permutation(obj_conditions))

conditions = dot_conditions + obj_conditions

print(f'number of total conditions: {len(conditions)}')
print(f'total duration: {(len(conditions)*5)/60} minutes')

# run experiment
exp.push_conditions(conditions)
exp.start()
