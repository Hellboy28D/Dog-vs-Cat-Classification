from colorsys import yiq_to_rgb
from utils import *;
from train import *;
from predict import *;

X_train_scaled = X_train/255
X_test_scaled = X_test/255

print(X_train_scaled)
print(X_test_scaled)

# Building the Neural Network
import tensorflow as tf 
import tensorflow_hub as hub

mobilenet_model = ''
pretrained_model = hub.KerasLayer(mobilenet_model, input_shape=(224,224,3), trainable=False)

num_of_classes = 2
model = tf.keras.Sequential([
    pretrained_model,
    tf.keras.layers.Dense(num_of_classes)
])

model.summary()

model.compile(
    optimizer = 'adam',
    loss = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
    metrics = ['acc']
)

model.fit(X_train_scaled, Y_train, epochs = 5)

score, acc = model.evaluate(X_test_scaled, Y_train)

input_image_path = input('')
input_image = cv2.imread(input_image_path)

cv2_imshow(input_image)
input_image_resize = cv2.resize(input_image, (224,224))
input_image_scaled = input_image_resize/255
image_reshaped =np.reshaped(input_image_scaled, [1,224,224,3])
input_prediction = model.predict(image_reshaped)
input_pred_label = np.argmax(input_prediction)

if input_pred_label == 0:
    print('The image represents a Cat')
else:
    print('The image represents a Dog')