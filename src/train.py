from fileinput import filename
from os import name
from stat import FILE_ATTRIBUTE_NORMAL
from tkinter import Image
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

os.mkdir('')

original_folder = ''
resized_folder = ''

for i in range(2000):

    filename = os.listdir(original_folder)
    img_path = original_folder+filename

    img = Image.open(img_path)
    img = img.resize((224,224))
    img = img.convert('RGB')

    newImgPath = resized_folder+filename
    img.save(newImgPath)

# Disply resized dog image
img = mpimg.imread('')
imgplt = plt.imshow(img)
plt.show()

# Disply resized cat image
img = mpimg.imread('')
imgplt = plt.imshow(img)
plt.show()

# creating a for loop to assign labels
filenames = os.listdir('')
labels = []

for i in range(2000):
    file_name = filenames[i]
    label = file_name[0:3]

    if label == 'dog':
        labels.append(1)
    
    else:
        labels.append(0)