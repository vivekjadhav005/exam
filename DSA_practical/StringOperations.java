//Write a Program to Create a String using an array and perform the following operations: a) Convert to uppercase and lowercase b) Compare two strings  


import java.util.Scanner;

public class StringOperations {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        String str[] = new String[2];

        System.out.print("Enter first string: ");
        str[0] = sc.nextLine();

        System.out.print("Enter second string: ");
        str[1] = sc.nextLine();

        System.out.println("\nFirst string in Uppercase: " + str[0].toUpperCase());

        System.out.println("First string in Lowercase: " + str[0].toLowerCase());

        if (str[0].equals(str[1])) {
            System.out.println("Both strings are equal.");
        } else {
            System.out.println("Both strings are not equal.");
        }

        sc.close();
    }
}

