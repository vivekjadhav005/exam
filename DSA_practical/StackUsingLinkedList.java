//Program to demonstrate Stack Operation using array or Linked List a) PUSH b) POP c) PEEK d) display 

import java.util.Scanner;

public class StackUsingLinkedList {

    static class Node {
        int data;
        Node next;

        Node(int data) {
            this.data = data;
            next = null;
        }
    }

    static Node top = null;

    // PUSH operation
    static void push(int data) {
        Node newNode = new Node(data);
        newNode.next = top;
        top = newNode;

        System.out.println("Element pushed successfully.");
    }

    // POP operation
    static void pop() {
        if (top == null) {
            System.out.println("Stack Underflow");
        } else {
            System.out.println("Deleted element: " + top.data);
            top = top.next;
        }
    }

    // PEEK operation
    static void peek() {
        if (top == null) {
            System.out.println("Stack is empty.");
        } else {
            System.out.println("Top element: " + top.data);
        }
    }

    // DISPLAY operation
    static void display() {
        if (top == null) {
            System.out.println("Stack is empty.");
        } else {
            Node temp = top;

            System.out.println("Stack elements:");

            while (temp != null) {
                System.out.println(temp.data);
                temp = temp.next;
            }
        }
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        int choice, data;

        do {
            System.out.println("\n1. PUSH");
            System.out.println("2. POP");
            System.out.println("3. PEEK");
            System.out.println("4. DISPLAY");
            System.out.println("5. EXIT");

            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {

                case 1:
                    System.out.print("Enter element: ");
                    data = sc.nextInt();
                    push(data);
                    break;

                case 2:
                    pop();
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
