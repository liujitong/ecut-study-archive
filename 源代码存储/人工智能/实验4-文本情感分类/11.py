from tensorflow import keras
import tensorflow as tf

input_length = 128
batchSize = 64
lstmSize = 64
dropoutRate = 0.3
learningRate = 0.0001
epoches = 100
dataPath = "E:/lzf/school/AI/TEST4/"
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
    # 读取数据
    sentiment_dataset = tf.data.TFRecordDataset(tfFile).map(decodeExample)
    train_dataset = sentiment_dataset.take(8000).batch(batchSize)
    val_dataset = sentiment_dataset.skip(8000).take(2000).batch(batchSize)
    test_dataset = sentiment_dataset.skip(10000).take(2000).batch(batchSize)

    # 模型构建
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
        metrics=[keras.metrics.SparseCategoricalAccuracy()],
    )
    # 1.以训练集损失为标准进行早停
    early_stopping_train_loss_callback = keras.callbacks.EarlyStopping(
        monitor='loss',  # 监控训练集损失
        mode='min',  # 损失越小越好
        patience=5,  # 如果训练损失在5个epoch内没有改善，则停止训练
        restore_best_weights=True  # 恢复最佳权重
    )
    # 2.以训练集正确率为标准进行早停
    early_stopping_train_acc_callback = keras.callbacks.EarlyStopping(
        monitor='sparse_categorical_accuracy',  # 监控训练集准确率
        mode='max',  # 准确率越高越好
        patience=5,  # 如果准确率在5个epoch内没有改善，则停止训练
        restore_best_weights=True  # 恢复最佳权重
    )
    # 3.以验证集损失为标准进行早停
    early_stopping_val_loss_callback = keras.callbacks.EarlyStopping(
        monitor='val_loss',  # 监控验证集损失
        mode='min',  # 损失越小越好
        patience=5,  # 如果验证集损失在5个epoch内没有改善，则停止训练
        restore_best_weights=True  # 恢复最佳权重
    )
    # 4.以验证集准确率为标准进行早停
    early_stopping_val_acc_callback = keras.callbacks.EarlyStopping(
        monitor='val_sparse_categorical_accuracy',  # 监控验证集准确率
        mode='max',  # 准确率越高越好
        patience=5,  # 如果准确率在5个epoch内没有改善，则停止训练
        restore_best_weights=True  # 恢复最佳权重
    )
    # 训练模型
    # history = model.fit(train_dataset, epochs=epoches, validation_data=val_dataset,
    #                     callbacks=[
    #                         early_stopping_train_loss_callback,
    #                     ],
    #                     verbose=2)
    # history = model.fit(train_dataset, epochs=epoches, validation_data=val_dataset,
    #                     callbacks=[
    #                         early_stopping_train_acc_callback,
    #                     ],
    #                     verbose=2)
    history = model.fit(train_dataset, epochs=epoches, validation_data=val_dataset,
                        callbacks=[
                            early_stopping_val_loss_callback,
                        ],
                        verbose=2)
    # history = model.fit(train_dataset, epochs=epoches, validation_data=val_dataset,
    #                     callbacks=[
    #                         early_stopping_val_acc_callback,
    #                     ],
    #                     verbose=2)

    # 从history对象中提取训练集和验证集的结果
    train_loss = history.history['loss'][-1]  # 获取最后一个epoch的训练损失
    train_accuracy = history.history['sparse_categorical_accuracy'][-1]  # 获取最后一个epoch的训练准确率
    val_loss = history.history['val_loss'][-1]  # 获取最后一个epoch的验证损失
    val_accuracy = history.history['val_sparse_categorical_accuracy'][-1]  # 获取最后一个epoch的验证准确率

    # 在测试集上评估模型
    result = model.evaluate(test_dataset, verbose=0)
    loss, accuracy = result
    print("训练集损失: {:.4f}".format(train_loss))
    print("训练集准确率: {:.4f}%".format(train_accuracy * 100))
    print("验证集损失: {:.4f}".format(val_loss))
    print("验证集准确率: {:.4f}%".format(val_accuracy * 100))
    print("测试集损失: {:.2f}".format(loss))
    print("测试集准确率: {:.2f}%".format(accuracy * 100))
    # 保存模型
    model.save(dataPath + "sentiment_model.h5")
    print("模型已保存至:", dataPath + "sentiment_model.h5")

    #predictions = model.predict(test_dataset)
    #print(predictions)



# -i https://mirrors.aliyun.com/pypi/simple