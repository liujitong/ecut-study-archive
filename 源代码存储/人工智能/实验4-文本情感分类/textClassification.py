from tensorflow import keras
import tensorflow as tf


input_length = 128
batchSize = 64
lstmSize = 64
dropoutRate = 0.3
learningRate = 0.0001
epoches = 100
dataPath = "F:\\正在学习的课程\\人工智能\\EXP\\SY4\\"
tfFile=dataPath + "sentiment.tfrecord"


def decodeExample(example):#解码
    feature_description = {
        'x': tf.io.FixedLenFeature([768 * input_length], tf.float32),
        'y': tf.io.FixedLenFeature([], tf.int64, default_value=0)
    }
    parsed = tf.io.parse_single_example(example, features=feature_description)
    x = tf.reshape(parsed['x'], (input_length, 768))
    y = parsed['y']
    return x, y


if __name__ == '__main__':
    sentiment_dataset = tf.data.TFRecordDataset(tfFile).map(decodeExample)
    train_dataset = sentiment_dataset.take(8000).batch(batchSize)
    val_dataset = sentiment_dataset.skip(8000).take(2000).batch(batchSize)
    test_dataset = sentiment_dataset.skip(10000).take(2000).batch(batchSize)

    model=keras.Sequential(
        [keras.Input(shape=(input_length, 768)),
         keras.layers.Masking(),
         keras.layers.BatchNormalization(),
         keras.layers.Dropout(dropoutRate),
         keras.layers.Bidirectional(
             keras.layers.LSTM(lstmSize, kernel_regularizer=keras.regularizers.l2(),
                               return_sequences=True)),
         keras.layers.LSTM(lstmSize, kernel_regularizer=keras.regularizers.l2()),
         keras.layers.Dropout(dropoutRate),
         keras.layers.Dense(2, activation="softmax", kernel_regularizer = keras.regularizers.l2())
        ]
    )

    model.compile(
        optimizer=keras.optimizers.Adamax(learning_rate=learningRate),
        loss=keras.losses.SparseCategoricalCrossentropy(),
        metrics=[keras.metrics.SparseCategoricalAccuracy()]
    )

    # 1. 以验证集的准确率作为早停标准（原始设置）
    early_stopping_val_acc = keras.callbacks.EarlyStopping(
        monitor='val_sparse_categorical_accuracy', mode='max',
        patience=5, restore_best_weights=True)
    # 2. 以验证集的损失函数作为早停标准
    early_stopping_val_loss = keras.callbacks.EarlyStopping(
        monitor='val_loss', mode='min',  # 注意这里是'min'，因为我们希望损失越小越好
        patience=5, restore_best_weights=True)
    # 3. 以训练集的损失函数作为早停标准
    early_stopping_train_loss = keras.callbacks.EarlyStopping(
        monitor='loss', mode='min',
        patience=5, restore_best_weights=True)
    # 4. 以训练集的准确率作为早停标准
    early_stopping_train_acc = keras.callbacks.EarlyStopping(
        monitor='sparse_categorical_accuracy', mode='max',
        patience=5, restore_best_weights=True)
    # 5. 以测试集的准确率作为早停标准
    early_stopping_test_acc = keras.callbacks.EarlyStopping(
        monitor='val_sparse_categorical_accuracy', mode='max',
        patience=5, restore_best_weights=True)
    # 6. 以测试集的损失函数作为早停标准
    early_stopping_test_loss = keras.callbacks.EarlyStopping(
        monitor='val_loss', mode='min',
        patience=5, restore_best_weights=True)

    history = model.fit(train_dataset, epochs=epoches, validation_data=val_dataset,
                          callbacks=[early_stopping_test_loss ], verbose=2)

    # 从history对象中提取训练集和验证集的结果
    train_loss = history.history['loss'][-1]  # 获取最后一个epoch的训练损失
    train_accuracy = history.history['sparse_categorical_accuracy'][-1]  # 获取最后一个epoch的训练准确率
    val_loss = history.history['val_loss'][-1]  # 获取最后一个epoch的验证损失
    val_accuracy = history.history['val_sparse_categorical_accuracy'][-1]  # 获取最后一个epoch的验证准确率

    result = model.evaluate(test_dataset, verbose=0)
    loss, accuracy = result
    print("模型在训练集上的损失函数值为：{:.4f}".format(train_loss))
    print("模型在训练集上的准确率为：{:.4f}%".format(train_accuracy * 100))
    print("模型在验证集上的损失函数值为：{:.4f}".format(val_loss))
    print("模型在验证集上的准确率为：{:.4f}%".format(val_accuracy * 100))
    print("模型在测试集上的损失函数值为：{:.2f}".format(loss))
    print("模型在测试集上的准确率为：{:.2f}%".format(accuracy * 100))
    model.save(dataPath + "sentiment_model.h5")
