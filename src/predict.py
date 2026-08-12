from colorsys import yiq_to_rgb
from utils import *;
from train import *;
from predict import *;

X_train_scaled = X_train/255
Y_train_scaled = X_test/255

print(X_train_scaled)
print(Y_train_scaled)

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

score, acc = model.evaluate(X_test_Scaled, Y_train)