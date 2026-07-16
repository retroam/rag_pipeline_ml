import numpy as np
import glob 
import os


def load_text_file(path):
    # TODO: read a UTF-8 text file at `path` and return its contents as one string.
    with open(path, encoding='utf-8') as f:
        read_data = f.read()
    return read_data


def load_text_directory(directory):
    # TODO: read every .txt file in `directory` and return their contents as a list of strings

    files = sorted(glob.glob(os.path.join(directory, "*.txt")))
    
    return [load_text_file(f) for f in files]