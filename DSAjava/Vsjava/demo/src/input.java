import java.util.Scanner; // This program demonstrate the use of scanner class to take input from user

public class input {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in); // Create a scanner object to read input from the console

        System.out.print("Enter your input: \n");
        int a = scanner.nextInt();
        int b = scanner.nextInt(); // Read a line of text from the user

        System.out.println(a + b);// print the user input to the console

        scanner.close(); // close the scanner object to free up resources
    }
}
