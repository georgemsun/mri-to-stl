import sys
import os
import shutil

# ANSI formatting codes
INFO = 1
IMPORTANT = 2
QUESTION = 3
PROMPT = 4
WARNING = 5
ERROR = 6
EMPHASIS = 7
UNDERLINE = 8
RESET = 9

ANSICODES = {
    INFO      : '\033[37m',        # Light grey
    IMPORTANT : '\033[92m\033[1m', # Green bold
    QUESTION  : '\033[36m\033[4m', # Blue underline
    PROMPT    : '\033[36m\033[1m', # Blue bold
    WARNING   : '\033[93m',        # Yellow
    ERROR     : '\033[91m',        # Red
    EMPHASIS  : '\033[1m',         # White bold
    UNDERLINE : '\033[4m',         # Underline
    RESET     : '\033[0m',         # Reset
}

def printmsg(*args):
    """
    Print messages with ANSI color/formatting codes.
    Pass formatting constants before or after each text block.
    """
    args_list = list(args)

    # Identify text blocks (non-formatting)
    text_indices = [i for i, v in enumerate(args_list) if v not in ANSICODES]

    for i, idx in enumerate(text_indices):
        # Determine slice for formatting codes
        end_idx = text_indices[i + 1] if i + 1 < len(text_indices) else len(args_list)
        format_codes = ''.join([ANSICODES[c] for c in args_list[idx + 1:end_idx]])
        msg_text = args_list[idx]
        print(f'{format_codes}{msg_text}{ANSICODES[RESET]}', end='')

def prompt(msg):
    """
    Print a message in formatted style and return user input.
    """
    printmsg(msg, UNDERLINE)
    return input(' ')

# Title and attribution
printmsg('\nNIfTI to STL', IMPORTANT, UNDERLINE)
printmsg('\nUsing ', INFO, 'https://github.com/amine0110/nifti-to-stl', INFO, UNDERLINE)
print('\n')

import nibabel as nib
import numpy as np
from stl import mesh
from skimage import measure

# Path to the nifti file (.nii, .nii.gz)
file_path = prompt('Image path (*.nii):').strip()

output_path = prompt('Output path (*.stl):').strip()

# Extract the numpy array
nifti_file = nib.load(file_path)
np_array = nifti_file.get_fdata()

verts, faces, normals, values = measure.marching_cubes(np_array, 0)
obj_3d = mesh.Mesh(np.zeros(faces.shape[0], dtype=mesh.Mesh.dtype))

for i, f in enumerate(faces):
    obj_3d.vectors[i] = verts[f]

# Save the STL file with the name and the path
obj_3d.save(output_path)

print()