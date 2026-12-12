
import os
import tensorflow as tf
from tensorflow.keras import layers, models

# BhoomiTech Dataset Path
DATASET_PATH = "dataset/PlantVillage"

# Image settings (8GB RAM laptop)
IMG_SIZE = (128, 128)
BATCH_SIZE = 8
EPOCHS = 5

print("BhoomiTech AI Training Started...")

# Load training dataset
train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

# Load validation dataset
val_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

class_names = train_ds.class_names
num_classes = len(class_names)

print("Total disease classes:", num_classes)
print("Classes:", class_names)

# Improve data loading
AUTOTUNE = tf.data.AUTOTUNE
train_ds = train_ds.prefetch(AUTOTUNE)
val_ds = val_ds.prefetch(AUTOTUNE)

# Build AI model
model = models.Sequential([
    layers.Input(shape=(128, 128, 3)),
    layers.Rescaling(1./255),

    layers.Conv2D(16, 3, activation="relu"),
    layers.MaxPooling2D(),

    layers.Conv2D(32, 3, activation="relu"),
    layers.MaxPooling2D(),

    layers.Conv2D(64, 3, activation="relu"),
    layers.MaxPooling2D(),

    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(num_classes, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Train AI
history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS
)

# Save trained model
os.makedirs("models", exist_ok=True)
model.save("models/bhoomitech_model.keras")

# Save class names
with open("models/class_names.txt", "w") as file:
    file.write("\n".join(class_names))

print("BhoomiTech AI Training Completed!")
print("Model saved successfully.")
