/*7. Write C function to perform the following operations on double ended queue [10]
a. Front insertion
b. Rear insertion
c. Front deletion
d. Rear deletion*/
#include <stdio.h>
#define MAX 100

typedef struct {
    int arr[MAX];
    int front;
    int rear;
    int size;
} Deque;

void initDeque(Deque *dq) {
    dq->front = -1;
    dq->rear = -1;
    dq->size = 0;
}

int isFull(Deque *dq) {
    return dq->size == MAX;
}

int isEmpty(Deque *dq) {
    return dq->size == 0;
}


// a. Front Insertion
void insertFront(Deque *dq, int key) {
    if (isFull(dq)) {
        printf("Deque Overflow! Cannot insert at front.\n");
        return;
    }

    if (isEmpty(dq)) {
        dq->front = 0;
        dq->rear = 0;
    } else {

        dq->front = (dq->front - 1 + MAX) % MAX;
    }

    dq->arr[dq->front] = key;
    dq->size++;
    printf("Inserted %d at Front\n", key);
}

// b. Rear Insertion
void insertRear(Deque *dq, int key) {
    if (isFull(dq)) {
        printf("Deque Overflow! Cannot insert at rear.\n");
        return;
    }

    if (isEmpty(dq)) {
        dq->front = 0;
        dq->rear = 0;
    } else {

        dq->rear = (dq->rear + 1) % MAX;
    }

    dq->arr[dq->rear] = key;
    dq->size++;
    printf("Inserted %d at Rear\n", key);
}

// c. Front Deletion
int deleteFront(Deque *dq) {
    if (isEmpty(dq)) {
        printf("Deque Underflow! No elements to delete from front.\n");
        return -1;
    }

    int item = dq->arr[dq->front];
    if (dq->front == dq->rear) {
        dq->front = -1;
        dq->rear = -1;
    } else {
        dq->front = (dq->front + 1) % MAX;
    }

    dq->size--;
    printf("Deleted %d from Front\n", item);
    return item;
}

// d. Rear Deletion
int deleteRear(Deque *dq) {
    if (isEmpty(dq)) {
        printf("Deque Underflow! No elements to delete from rear.\n");
        return -1;
    }

    int item = dq->arr[dq->rear];
    if (dq->front == dq->rear) {
        dq->front = -1;
        dq->rear = -1;
    } else {
        dq->rear = (dq->rear - 1 + MAX) % MAX;
    }

    dq->size--;
    printf("Deleted %d from Rear\n", item);
    return 0;
}
