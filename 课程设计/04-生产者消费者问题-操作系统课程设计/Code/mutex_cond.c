//基于条件变量和互斥锁的环形缓冲区实现
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <stdbool.h>
#include <unistd.h>

#define N_ELEMS 1  // 每个节点只包含一个数据元素
#define BUFFER_SIZE 20  // 环形缓冲区总容量
bool stop = false;

typedef struct Node {
    int data;       // 数据存储
    struct Node* next;
} Node;

typedef struct {
    Node* head;  // 指向头节点的指针（虚拟头节点，不存储数据）
    Node* tail;  // 指向尾节点的指针
    Node* current;  // 指向下一个可插入/可取出数据的位置的指针
    int size;    // 缓冲区中有效数据数量
    pthread_mutex_t mutex; // 互斥锁，保护缓冲区结构
    pthread_cond_t not_empty; // 条件变量，表示缓冲区非空
    pthread_cond_t not_full;  // 条件变量，表示缓冲区未满
    int logical_pos;  // 逻辑位置索引，用于跟踪下一个数据应该存储在哪里
} CircularBuffer;

// 缓冲区初始化与销毁

void init_buffer(CircularBuffer* buffer) {
    // 创建一个虚拟头节点，它不存储任何数据，只是作为链表的起点
    buffer->head = (Node*)malloc(sizeof(Node));
    buffer->head->next = NULL;
    buffer->tail = buffer->head;
    buffer->current = buffer->head->next;  // 初始时，current指向NULL，表示缓冲区为空
    buffer->size = 0;
    pthread_mutex_init(&buffer->mutex, NULL);
    pthread_cond_init(&buffer->not_empty, NULL);
    pthread_cond_init(&buffer->not_full, NULL);
    buffer->logical_pos = 0;  // 逻辑位置索引初始化为0
}

void destroy_buffer(CircularBuffer* buffer) {
    Node* current = buffer->head;
    Node* next;
    while (current != NULL) {
        next = current->next;
        free(current);
        current = next;
    }
    pthread_mutex_destroy(&buffer->mutex);
    pthread_cond_destroy(&buffer->not_empty);
    pthread_cond_destroy(&buffer->not_full);
}

// 生产者函数
void* producer(void* arg) {
    CircularBuffer* buffer = (CircularBuffer*)arg;

    while (!stop) {  // 生产者无限循环生产数据
        pthread_mutex_lock(&buffer->mutex);

        while (buffer->size == BUFFER_SIZE) {
            // 缓冲区已满，等待
            pthread_cond_wait(&buffer->not_full, &buffer->mutex);
        }

        // 插入数据
        int value = rand() % 100;  // 生成一个随机数作为生产的数据
        Node* new_node = (Node*)malloc(sizeof(Node));
        new_node->data = value;

        // 将新节点添加到链表末尾，并更新tail指针
        buffer->tail->next = new_node;
        buffer->tail = new_node;
        buffer->tail->next = NULL;  // 确保新节点是链表的最后一个节点

        // 如果current是NULL（表示缓冲区之前为空），则将其指向新节点
        if (buffer->current == NULL) {
            buffer->current = new_node;
        }

        // 更新逻辑位置索引和缓冲区大小
        buffer->logical_pos = (buffer->logical_pos + 1) % BUFFER_SIZE;
        buffer->size++;

        // 输出生产者日志
        int logical_pos = (buffer->logical_pos - 1 + BUFFER_SIZE) % BUFFER_SIZE;
        printf("生产者: 插入数据 %d 到逻辑位置 %d\n", value, logical_pos);

        // 通知消费者有数据可读
        pthread_cond_signal(&buffer->not_empty);

        pthread_mutex_unlock(&buffer->mutex);

        // 模拟生产时间
        sleep(1);
    }
    return NULL;
}

// 消费者函数
void* consumer(void* arg) {
    CircularBuffer* buffer = (CircularBuffer*)arg;
    int value;

    while (!stop) {  // 消费者无限循环消费数据
        pthread_mutex_lock(&buffer->mutex);

        while (buffer->size == 0 && !stop) {
            // 缓冲区为空且不停止，等待
            pthread_cond_wait(&buffer->not_empty, &buffer->mutex);
        }

        if (stop) {
            pthread_mutex_unlock(&buffer->mutex);
            break;
        }

        // 取出数据
        Node* temp = buffer->head->next;  // 跳过头节点
        value = temp->data;

        // 从链表中删除取出的节点，并更新head和tail指针
        buffer->head->next = temp->next;
        if (buffer->tail == temp) {
            buffer->tail = buffer->head->next ? buffer->head->next : buffer->head;
        }
        if (temp == buffer->current) {
            buffer->current = buffer->current->next;
            if (buffer->current == NULL) {
                buffer->tail = buffer->head;
            }
        }

        free(temp);

        // 更新缓冲区大小
        buffer->size--;

        // 输出消费者日志
        int logical_pos = (buffer->logical_pos + BUFFER_SIZE - buffer->size) % BUFFER_SIZE;
        printf("消费者：在逻辑位置 %d 取出数据 %d\n", logical_pos, value);

        // 通知生产者有空闲空间
        pthread_cond_signal(&buffer->not_full);

        pthread_mutex_unlock(&buffer->mutex);

        // 模拟消费时间
        sleep(1);
    }
    return NULL;
}

// 主函数
int main() {
    pthread_t producers[10], consumers[10];
    CircularBuffer buffer;

    init_buffer(&buffer);

    // 创建生产者线程
    for (int i = 0; i < 10; i++) {
        pthread_create(&producers[i], NULL, producer, &buffer);
    }

    // 创建消费者线程
    for (int i = 0; i < 10; i++) {
        pthread_create(&consumers[i], NULL, consumer, &buffer);
    }
    
    // 等待一段时间后停止
    sleep(30);  // 例如，运行30秒后停止
    stop = true;

    // 等待所有线程结束
    for (int i = 0; i < 10; i++) {
        pthread_join(producers[i], NULL);
        pthread_join(consumers[i], NULL);
    }

    destroy_buffer(&buffer);

    return 0;
}