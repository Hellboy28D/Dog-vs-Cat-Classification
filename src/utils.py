import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from sklearn.model_selection import train_test_split

from zipFile import ZipFile
dataset = ''

with ZipFile(dataset, 'r') as zip:
    zip.extractall()
    print('The dataset is extracted')


import os
#counting the number of files in train folder
path, dirs, files = next(os.walk(''))
file_count = len(files)
print('Number of images: ', file_count)

file_names = os.listdir('')
print(file_names)

# Disply dog image
img = mpimg.imread('')
imgplt = plt.imshow(img)
plt.show()

# Disply cat image
img = mpimg.imread('')
imgplt = plt.imshow(img)
plt.show()