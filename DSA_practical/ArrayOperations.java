package DSA_practical;
//Question: Write a Program to Create a 1-D Array and perform the following operations:
//a) Read n elements
//b) Display elements
//c) Find sum and average

import java.util.Scanner;

public class ArrayOperations {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n, sum = 0;
        double average;

        System.out.print("Enter number of elements: ");
        n = sc.nextInt();

        int arr[] = new int[n];

        System.out.println("Enter array elements:");

        for (int i = 0; i < n; i++) {
            arr[i] = sc.nextInt();
            sum = sum + arr[i];
        }

        System.out.println("Array elements are:");

        for (int i = 0; i < n; i++) {
            System.out.print(arr[i] + " ");
        }

        average = (double) sum / n;

        System.out.println("\nSum = " + sum);
        System.out.println("Average = " + average);

        sc.close();
    }
}