import math
import numpy as np
import random
from helper_methods import * 

def make_random_image(size) -> np.ndarray:
  '''
  returns a random greyscale image of a given size
  '''
  randpixels = np.random.randint(0, 255, size, dtype=np.uint8)
  return randpixels

def copy_genome_images(ingene: np.ndarray) -> np.ndarray:
    """Create a copy of the input genome."""
    return np.copy(ingene)

def maybe_mutated(gene: int):
   if probability(0.01):
      return np.random.randint(0, 255)
   else:
      return gene

def exchange_genes(mygenes, othergenes, diff):
  '''
  Given two genomes (as 2d numpy arrays) of the same shape, 
  creates two children by picking each gene at random from one of the parents.
  '''
  assert mygenes.shape == othergenes.shape, "Genomes must have the same shape"
    
  # Create empty arrays with the same shape as parents
  c = np.empty_like(mygenes)

  # Iterate over rows and columns
  for i in range(mygenes.shape[0]):  # Row-wise iteration
    for j in range(mygenes.shape[1]):  # Column-wise iteration
        if probability(0.7):
            c[i, j] = maybe_mutated(othergenes[i, j])
        else:
            c[i, j] = mygenes[i, j]

  return c

def eval_fun_images(im1: np.ndarray, im2: np.ndarray) -> float:
    '''
    evaluate fitness
    '''

    return abs_diff_images(im1, im2)


def abs_diff_images(im1: np.ndarray, im2: np.ndarray) -> float:
    '''
  calculates the sum squared error between two immages
  '''

    im1_64 = im1.astype(np.int64)
    im2_64 = im2.astype(np.int64)

    diff = im1_64 - im2_64

    #square of diffs
    diff = np.square(diff)
    diff_vals = np.sum(diff)
    return diff_vals

def normalize(value, cols):
  return 1.0 - value/(255*255*(cols**2))