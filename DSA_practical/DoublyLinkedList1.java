// Write a Program to Create Doubly List and perform following operations: a) Insert node from front b) delete node from front c)Display


import java.util.Scanner;

public class DoublyLinkedList {

    static class Node {
        int data;
        Node prev, next;

        Node(int data) {
            this.data = data;
            prev = null;
            next = null;
        }
    }

    static Node head = null;

    // Insert node from front
    static void insertFront(int data) {

        Node newNode = new Node(data);

        if (head != null) {
            newNode.next = head;
            head.prev = newNode;
        }

        head = newNode;

        System.out.println("Node inserted successfully.");
    }

    // Delete node from front
    static void deleteFront() {

        if (head == null) {
            System.out.println("List is empty.");
        } else {
            head = head.next;

            if (head != null) {
                head.prev = null;
            }

            System.out.println("Node deleted successfully.");
        }
    }

    // Display linked list
    static void display() {

        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        Node temp = head;

        System.out.print("Doubly Linked List: ");

        while (temp != null) {
            System.out.print(temp.data + " <-> ");
            temp = temp.next;
        }

        System.out.println("NULL");
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int choice, data;

        do {
            System.out.println("\n1. Insert Front");
            System.out.println("2. Delete Front");
            System.out.println("3. Display");
            System.out.println("4. Exit");

            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {

                case 1:
                    System.out.print("Enter data: ");
                    data = sc.nextInt();
                    insertFront(data);
                    break;

                case 2:
                    deleteFront();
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

