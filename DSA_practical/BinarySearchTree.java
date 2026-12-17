//Write a Program to implement a Binary Search Tree using recursion and perform following operations:
//a) Insert b) in order b)post order c)preorder



import java.util.Scanner;

class Node {
    int data;
    Node left, right;

    Node(int value) {
        data = value;
        left = right = null;
    }
}

public class BinarySearchTree {

    static Node root = null;

    // Insert a node using recursion
    static Node insert(Node root, int value) {
        if (root == null) {
            return new Node(value);
        }

        if (value < root.data) {
            root.left = insert(root.left, value);
        } else if (value > root.data) {
            root.right = insert(root.right, value);
        }

        return root;
    }

    // Inorder Traversal (Left, Root, Right)
    static void inorder(Node root) {
        if (root != null) {
            inorder(root.left);
            System.out.print(root.data + " ");
            inorder(root.right);
        }
    }

    // Postorder Traversal (Left, Right, Root)
    static void postorder(Node root) {
        if (root != null) {
            postorder(root.left);
            postorder(root.right);
            System.out.print(root.data + " ");
        }
    }

    // Preorder Traversal (Root, Left, Right)
    static void preorder(Node root) {
        if (root != null) {
            System.out.print(root.data + " ");
            preorder(root.left);
            preorder(root.right);
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int choice, value;

        do {
            System.out.println("\n--- Binary Search Tree ---");
            System.out.println("1. Insert");
            System.out.println("2. Inorder Traversal");
            System.out.println("3. Postorder Traversal");
            System.out.println("4. Preorder Traversal");
            System.out.println("5. Exit");
            System.out.print("Enter your choice: ");

            choice = sc.nextInt();

            switch (choice) {
                case 1:
                    System.out.print("Enter value: ");
                    value = sc.nextInt();
                    root = insert(root, value);
                    System.out.println("Node inserted successfully.");
                    break;

                case 2:
                    System.out.print("Inorder: ");
                    inorder(root);
                    System.out.println();
                    break;

                case 3:
                    System.out.print("Postorder: ");
                    postorder(root);
                    System.out.println();
                    break;

                case 4:
                    System.out.print("Preorder: ");
                    preorder(root);
                    System.out.println();
                    break;

                case 5:
                    System.out.println("Exiting...");
                    break;

                default:
                    System.out.println("Invalid choice!");
            }

        } while (choice != 5);

        sc.close();
    }
}
```

