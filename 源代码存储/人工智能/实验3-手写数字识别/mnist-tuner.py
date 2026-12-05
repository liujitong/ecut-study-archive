import numpy as np
import keras
from keras import layers
import keras_tuner

# 定义构建模型的函数
def build_model(hp):
    activation = hp.Choice(name="activation", values=["relu"])  # 减小搜索范围
    dropout = hp.Float(name="dropout", min_value=0.1, max_value=0.5, step=0.2)  # 减小搜索范围
    optimizer = hp.Choice(name="optimizer", values=["Adam"])  # 减小搜索范围

    model = keras.Sequential()
    for i in range(hp.Int("num_layers", 1, 2)):  # 减小搜索范围
        model.add(
            layers.Conv2D(
                filters=hp.Int(f"filters_{i}", min_value=32, max_value=64, step=32),  # 减小搜索范围
                kernel_size=hp.Int(f"kernel_size_{i}", min_value=2, max_value=3, step=1),  # 减小搜索范围
                activation=activation,
                padding="same"
            )
        )
        model.add(
            layers.MaxPooling2D(
                pool_size=hp.Int(f"pool_size_{i}", min_value=2, max_value=2, step=1),  # 减小搜索范围
                padding="same"
            )
        )
    model.add(layers.Flatten())
    if hp.Boolean("dropout_layer"):
        model.add(layers.Dropout(rate=dropout))
    model.add(layers.Dense(num_classes, activation="softmax"))
    model.compile(loss="categorical_crossentropy", optimizer=optimizer, metrics=["accuracy"])

    return model

# Model / data parameters
num_classes = 10
epochs = 15
batch_size = 128

# 数据加载与预处理
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
x_train = x_train.astype("float32") / 255
x_test = x_test.astype("float32") / 255
x_train = np.expand_dims(x_train, -1)
x_test = np.expand_dims(x_test, -1)
y_train = keras.utils.to_categorical(y_train, num_classes)
y_test = keras.utils.to_categorical(y_test, num_classes)

# 模型构建（使用Keras Tuner进行网格搜索）
tuner = keras_tuner.GridSearch(
    hypermodel=build_model,
    objective="val_accuracy",
    max_trials=10,  # 确保搜索的模型数量不小于10个
    executions_per_trial=1,
    overwrite=True,
    directory="c:/edu/ai/",
    project_name="mnist_grid_search",
)

# 定义超参数搜索空间（已在build_model函数中定义，这里不再重复）
# tuner.search_space_summary()  # 可选，查看搜索空间摘要

# 最优模型搜索
tuner.search(x_train, y_train, batch_size=batch_size, epochs=epochs, validation_split=0.1, verbose=1)

# 获取并打印最优模型的搜索结果
tuner.results_summary()

# 获取最优模型
best_hps = tuner.get_best_hyperparameters(num_trials=1)[0]
best_model = tuner.hypermodel.build(best_hps)
best_model.summary()

# 测试最优模型的性能
score = best_model.evaluate(x_test, y_test, verbose=0)
print("Test loss:", score[0])
print("Test accuracy:", score[1])