//Write a Java program to create a Circular Singly Linked List and perform the following operations:
//1. Insert node from first.
//2. Delete node from last.
//3. Display the linked list.

import java.util.Scanner;

public class CircularSinglyLinkedList {

    static class Node {
        int data;
        Node next;

        Node(int data) {
            this.data = data;
            next = null;
        }
    }

    static Node head = null;

    // Insert node from first
    static void insertFirst(int data) {

        Node newNode = new Node(data);

        if (head == null) {
            head = newNode;
            newNode.next = head;
        } else {
            Node temp = head;

            while (temp.next != head) {
                temp = temp.next;
            }

            newNode.next = head;
            temp.next = newNode;
            head = newNode;
        }

        System.out.println("Node inserted successfully.");
    }

    // Delete node from last
    static void deleteLast() {

        if (head == null) {
            System.out.println("List is empty.");
        } 
        else if (head.next == head) {
            head = null;
            System.out.println("Last node deleted.");
        } 
        else {
            Node temp = head;

            while (temp.next.next != head) {
                temp = temp.next;
            }

            temp.next = head;

            System.out.println("Last node deleted.");
        }
    }

    // Display circular linked list
    static void display() {

        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        Node temp = head;

        System.out.print("Circular Linked List: ");

        do {
            System.out.print(temp.data + " -> ");
            temp = temp.next;
        } while (temp != head);

        System.out.println("(Back to Head)");
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int choice, data;

        do {
            System.out.println("\n1. Insert First");
            System.out.println("2. Delete Last");
            System.out.println("3. Display");
            System.out.println("4. Exit");

            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {

                case 1:
                    System.out.print("Enter data: ");
                    data = sc.nextInt();
                    insertFirst(data);
                    break;

                case 2:
                    deleteLast();
                    break;

                case 3:
                    display();
                    break;

                case 4:
                    System.out.println("Exiting program.");
                    break;

                default:
                    System.out.println("Invalid choice.");
            }

        } while (choice != 4);

        sc.close();
    }
}

