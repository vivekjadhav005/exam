//Program to check given String is palindrom or not

import java.util.Scanner;

public class StringPalindrome {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        String str, rev = "";

        System.out.print("Enter a string: ");
        str = sc.nextLine();

        for (int i = str.length() - 1; i >= 0; i--) {
            rev = rev + str.charAt(i);
        }

        if (str.equalsIgnoreCase(rev)) {
            System.out.println("Given string is Palindrome.");
        } else {
            System.out.println("Given string is not Palindrome.");
        }

        sc.close();
    }
}

