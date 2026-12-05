#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <semaphore.h>
#include <stdbool.h>
#include <unistd.h>

#define N_ELEMS 1      // 每个节点只包含一个数据元素
#define BUFFER_SIZE 20 // 环形缓冲区总容量
bool stop = false;

typedef struct Node
{
  int data;        // 数据存储
  int logical_pos; // 逻辑位置索引
  struct Node *next;
} Node;

typedef struct
{
  Node *head;            // 指向头节点的指针（虚拟头节点，不存储数据）
  Node *tail;            // 指向尾节点的指针
  Node *current;         // 指向下一个可插入/可取出数据的位置的指针
  int size;              // 缓冲区中有效数据数量
  sem_t empty;           // 信号量，表示缓冲区空闲空间
  sem_t full;            // 信号量，表示缓冲区已占用空间
  pthread_mutex_t mutex; // 互斥锁，保护缓冲区结构
  int logical_pos;       // 逻辑位置索引，用于跟踪下一个数据应该存储在哪里
} CircularBuffer;

// 缓冲区初始化与销毁

void init_buffer(CircularBuffer *buffer)
{
  // 创建一个虚拟头节点，它不存储任何数据，只是作为链表的起点
  buffer->head = (Node *)malloc(sizeof(Node));
  buffer->head->next = NULL;
  buffer->tail = buffer->head;
  buffer->current = buffer->head->next; // 初始时，current指向NULL，表示缓冲区为空
  buffer->size = 0;
  sem_init(&buffer->empty, 0, BUFFER_SIZE);
  sem_init(&buffer->full, 0, 0);
  pthread_mutex_init(&buffer->mutex, NULL);
  buffer->logical_pos = 0; // 逻辑位置索引初始化为0
}

void destroy_buffer(CircularBuffer *buffer)
{
  Node *current = buffer->head;
  Node *next;
  while (current != NULL)
  {
    next = current->next;
    free(current);
    current = next;
  }
  sem_destroy(&buffer->empty);
  sem_destroy(&buffer->full);
  pthread_mutex_destroy(&buffer->mutex);
}

void *producer(void *arg)
{
  CircularBuffer *buffer = (CircularBuffer *)arg;

  while (!stop)
  { // 添加退出条件
    sem_wait(&buffer->empty);
    pthread_mutex_lock(&buffer->mutex);

    // 插入数据
    int value = rand() % 100;
    Node *new_node = (Node *)malloc(sizeof(Node));
    new_node->data = value;
    new_node->logical_pos = buffer->logical_pos;

    buffer->tail->next = new_node;
    buffer->tail = new_node;
    buffer->tail->next = NULL;

    if (buffer->current == NULL)
    {
      buffer->current = new_node;
    }

    buffer->logical_pos = (buffer->logical_pos + 1) % BUFFER_SIZE;
    buffer->size++;

    int logical_pos = (buffer->logical_pos - 1 + BUFFER_SIZE) % BUFFER_SIZE;
    printf("生产者: 插入数据 %d 到逻辑位置 %d\n", value, logical_pos);

    pthread_mutex_unlock(&buffer->mutex);
    sem_post(&buffer->full);

    sleep(1);
  }
  return NULL;
}

void *consumer(void *arg)
{
  CircularBuffer *buffer = (CircularBuffer *)arg;
  int value;

  while (!stop)
  { // 添加退出条件
    sem_wait(&buffer->full);
    pthread_mutex_lock(&buffer->mutex);

    Node *temp = buffer->head->next;
    value = temp->data;
    int logical_pos = temp->logical_pos;

    if (temp == buffer->current)
    {
      buffer->current = buffer->current->next;
      if (buffer->current == NULL)
      {
        buffer->tail = buffer->head;
      }
    }

    buffer->head->next = temp->next;
    if (buffer->tail == temp)
    {
      buffer->tail = buffer->head->next ? buffer->head->next : buffer->head;
    }
    free(temp);

    buffer->size--;

    printf("消费者：在逻辑位置 %d 取出数据 %d\n", logical_pos, value);

    pthread_mutex_unlock(&buffer->mutex);
    sem_post(&buffer->empty);

    sleep(1);
  }
  return NULL;
}

// 主函数
int main()
{
  pthread_t producers[10], consumers[10];
  CircularBuffer buffer;

  init_buffer(&buffer);

  // 创建生产者线程
  for (int i = 0; i < 10; i++)
  {
    pthread_create(&producers[i], NULL, producer, &buffer);
  }

  // 创建消费者线程
  for (int i = 0; i < 10; i++)
  {
    pthread_create(&consumers[i], NULL, consumer, &buffer);
  }

  // 模拟运行一段时间后停止
  sleep(30); // 例如，运行30秒后停止
  stop = true;

  // 等待所有线程结束
  for (int i = 0; i < 10; i++)
  {
    pthread_join(producers[i], NULL);
    pthread_join(consumers[i], NULL);
  }

  destroy_buffer(&buffer);

  return 0;
}