import tensorflow as tf
import keras_nlp


dataPath = "F:\\正在学习的课程\\人工智能\\EXP\\SY4\\"
dataFile = dataPath + "sentiment.txt"
labelFile = dataPath + "sentiment_label.txt"
tfFile = dataPath + "sentiment1.tfrecord"
output_length = 256
batchSize = 64
presetModel="bert_base_zh"


def encodeExample(x, y):
    dataFeatures = {
        'x': tf.train.Feature(float_list=tf.train.FloatList(value=x.flatten())),
        'y': tf.train.Feature(int64_list=tf.train.Int64List(value=[y]))
    }
    example = tf.train.Example(features=tf.train.Features(feature=dataFeatures)).SerializeToString()
    return example


if __name__ == '__main__':
    preprocessor = keras_nlp.models.BertPreprocessor.from_preset(presetModel, sequence_length=output_length)
    bert_backbone = keras_nlp.models.BertBackbone.from_preset(presetModel)

    x = tf.data.TextLineDataset(dataFile).batch(batchSize)
    x = x.map(preprocessor, num_parallel_calls=tf.data.AUTOTUNE)

    y = tf.data.TextLineDataset(labelFile)
    y = y.map(lambda e: tf.strings.to_number(e, tf.int64)).batch(batchSize)
    dataset = tf.data.Dataset.zip((x, y))

    print("Transforming ")
    #引入计时器
    import time
    start = time.time()
    #获取内存峰值
    import tracemalloc
    tracemalloc.start()
    #开始转换
    with tf.io.TFRecordWriter(tfFile) as tfWriter:
        for tokens, labels in dataset:
            embeddings = bert_backbone(tokens)["sequence_output"].numpy()
            ls = labels.numpy()
            for i in range(len(ls)):
                example = encodeExample(embeddings[i,:,:], ls[i])
                tfWriter.write(example)
            #输出目前的进度
            print('已用时间'+str(time.time()-start), end=" ")
            #输出正在使用
            current, peak = tracemalloc.get_traced_memory()
            print(f"当前内存使用量为 {current / 10**6}MB; 峰值为 {peak / 10**6}MB")
            print("======")
    tfWriter.close()
    #输出内存峰值
    current, peak = tracemalloc.get_traced_memory()
    print(f"当前内存使用量为 {current / 10**6}MB; 峰值为 {peak / 10**6}MB")
    tracemalloc.stop()
    #输出总共用时
    print('总共用时'+str(time.time()-start))
    print("Done")
