// Program to Demonstrate Queue Using Array or Liked list a) ENQUEUE b) DEQUEUE c) PEEK d) display 

import java.util.Scanner;

public class QueueOperations {

    static int queue[] = new int[100];
    static int front = -1, rear = -1;

    // ENQUEUE operation
    static void enqueue(int data) {
        if (rear == queue.length - 1) {
            System.out.println("Queue Overflow");
        } else {
            if (front == -1) {
                front = 0;
            }
            queue[++rear] = data;
            System.out.println("Element inserted successfully.");
        }
    }

    // DEQUEUE operation
    static void dequeue() {
        if (front == -1 || front > rear) {
            System.out.println("Queue Underflow");
        } else {
            System.out.println("Deleted element: " + queue[front]);
            front++;

            if (front > rear) {
                front = rear = -1;
            }
        }
    }

    // PEEK operation
    static void peek() {
        if (front == -1) {
            System.out.println("Queue is empty.");
        } else {
            System.out.println("Front element: " + queue[front]);
        }
    }

    // DISPLAY operation
    static void display() {
        if (front == -1) {
            System.out.println("Queue is empty.");
        } else {
            System.out.println("Queue elements:");

            for (int i = front; i <= rear; i++) {
                System.out.print(queue[i] + " ");
            }

            System.out.println();
        }
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        int choice, data;

        do {
            System.out.println("\n1. ENQUEUE");
            System.out.println("2. DEQUEUE");
            System.out.println("3. PEEK");
            System.out.println("4. DISPLAY");
            System.out.println("5. EXIT");

            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {

                case 1:
                    System.out.print("Enter element: ");
                    data = sc.nextInt();
                    enqueue(data);
                    break;

                case 2:
                    dequeue();
                    break;

                case 3:
                    peek();
                    break;

                case 4:
                    display();
                    break;

                case 5:
                    System.out.println("Exiting program.");
                    break;

                default:
                    System.out.println("Invalid choice.");
            }

        } while (choice != 5);

        sc.close();
    }
}
