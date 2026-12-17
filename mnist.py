import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
import matplotlib.pyplot as plt

tf.keras.utils.set_random_seed(42)

# 1. Load and preprocess
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = x_train[..., np.newaxis].astype("float32") / 255.0
x_test = x_test[..., np.newaxis].astype("float32") / 255.0

# Keep the last 10,000 training images for validation
x_val, y_val = x_train[-10000:], y_train[-10000:]
x_train, y_train = x_train[:-10000], y_train[:-10000]


# 2. Build an improved network (CNN) with data augmentation
def build_model(activation, optimizer):
    model = models.Sequential([
        layers.Input(shape=(28, 28, 1)),

        # Augmentation (only active during training)
        layers.RandomRotation(0.03, fill_mode="constant"),
        layers.RandomTranslation(0.1, 0.1, fill_mode="constant"),
        layers.RandomZoom(0.1, fill_mode="constant"),

        layers.Conv2D(32, 3, activation=activation),
        layers.MaxPooling2D(),
        layers.Conv2D(64, 3, activation=activation),
        layers.MaxPooling2D(),

        layers.Flatten(),
        layers.Dense(128, activation=activation),
        layers.Dropout(0.3),
        layers.Dense(10, activation="softmax"),
    ])
    model.compile(optimizer=optimizer,
                  loss="sparse_categorical_crossentropy",
                  metrics=["accuracy"])
    return model


# 3. Experiment with activation functions and optimizers
experiments = [
    ("relu", "adam"),
    ("elu", "adam"),
    ("tanh", "adam"),
    ("relu", "rmsprop"),
    ("relu", "sgd"),
]

results = {}
for activation, optimizer in experiments:
    print(f"\nTesting activation={activation}, optimizer={optimizer}")
    model = build_model(activation, optimizer)
    history = model.fit(x_train, y_train, epochs=3, batch_size=128,
                        validation_data=(x_val, y_val))
    results[(activation, optimizer)] = history.history["val_accuracy"][-1]

print("\nValidation accuracy:")
for (activation, optimizer), acc in results.items():
    print(f"{activation:5} + {optimizer:8}: {acc:.2%}")

best_activation, best_optimizer = max(results, key=results.get)
print(f"\nBest: {best_activation} + {best_optimizer}")

# 4. Train the best combination for longer
model = build_model(best_activation, best_optimizer)
early_stop = tf.keras.callbacks.EarlyStopping(
    monitor="val_loss", patience=3, restore_best_weights=True)
history = model.fit(x_train, y_train, epochs=15, batch_size=128,
                    validation_data=(x_val, y_val),
                    callbacks=[early_stop])

# 5. Evaluate
test_loss, test_accuracy = model.evaluate(x_test, y_test)
print(f"Test loss: {test_loss:.4f}")
print(f"Test accuracy: {test_accuracy:.2%}")

# Training curves
plt.plot(history.history["accuracy"], label="Training")
plt.plot(history.history["val_accuracy"], label="Validation")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.show()

# Confusion matrix
predicted = model.predict(x_test).argmax(axis=1)
matrix = tf.math.confusion_matrix(y_test, predicted).numpy()
plt.imshow(matrix, cmap="Blues")
plt.xticks(range(10))
plt.yticks(range(10))
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.colorbar()
plt.show()

# Sample predictions (red title = wrong)
plt.figure(figsize=(10, 4))
for i in range(10):
    plt.subplot(2, 5, i + 1)
    plt.imshow(x_test[i].squeeze(), cmap=plt.cm.binary)
    color = "green" if predicted[i] == y_test[i] else "red"
    plt.title(f"Pred {predicted[i]} / True {y_test[i]}", color=color)
    plt.axis("off")
plt.tight_layout()
plt.show()