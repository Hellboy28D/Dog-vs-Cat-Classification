from os import name
from stat import FILE_ATTRIBUTE_NORMAL
from utils import *;


# Resizing all the images
file_names = os.listdir('')

for i in range(5):

    name = file_names[i]
    print(name[0:3]) 

file_names = os.listdir('')

dog_count = 0
cat_count = 0


for img_file in file_names:
    name = img_file[0:3]

    if name == 'dog':
        dog_count += 1
    else:
        cat_count +=1
print('Number of dog images = ', dog_count)
print('Number of cat images = ', cat_count)

