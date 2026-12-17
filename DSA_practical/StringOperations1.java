// Write a Program to Create a String using an arrayand perform the following operations:a) Convert to uppercase and lowercase b) Compare two strings c) Check whether two strings are anagrams


import java.util.Scanner;
import java.util.Arrays;

public class StringOperations {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        String str[] = new String[2];

        System.out.print("Enter first string: ");
        str[0] = sc.nextLine();

        System.out.print("Enter second string: ");
        str[1] = sc.nextLine();

        // Uppercase and Lowercase
        System.out.println("Uppercase: " + str[0].toUpperCase());
        System.out.println("Lowercase: " + str[0].toLowerCase());

        // Compare two strings
        if (str[0].equalsIgnoreCase(str[1])) {
            System.out.println("Both strings are equal.");
        } else {
            System.out.println("Both strings are not equal.");
        }

        // Check Anagram
        String s1 = str[0].replaceAll("\\s", "").toLowerCase();
        String s2 = str[1].replaceAll("\\s", "").toLowerCase();

        char a[] = s1.toCharArray();
        char b[] = s2.toCharArray();

        Arrays.sort(a);
        Arrays.sort(b);

        if (Arrays.equals(a, b)) {
            System.out.println("Strings are Anagrams.");
        } else {
            System.out.println("Strings are not Anagrams.");
        }

        sc.close();
    }
}

