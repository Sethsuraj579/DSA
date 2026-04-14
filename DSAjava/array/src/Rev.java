
// Exception and Error classes definition
/*import java.io.IOException;
import java.io.FileInputStream;
import java.io.FileOutputStream;*/

/*import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;*/
import java.io.*;

public class Rev {
    // using a try-catch and finally block to handle exceptions
    /*
     * public static void main(String[] args) {
     * // This is an Unchecked Exception
     * try {
     * // Simulating an exception
     * int r = 10 / 0; // This will throw ArithmeticException
     * System.out.println(r); // This line will not execute
     * } catch (ArithmeticException e) {
     * System.out.println("Caught an exception: " + e.getMessage());
     * } finally {
     * System.out.println("This block always executes.");
     * }
     * }
     */

    // Use of throws and throw keyword
    /*
     * public static void checkAge(int age) throws Exception { // use of throws
     * keyword
     * if (age < 18) {
     * throw new Exception("Age must be 18 or older"); // use of throw keyword
     * } else {
     * System.out.println("Age is valid: " + age);
     * }
     * }
     * 
     * public static void main(String[] args) {
     * // This is a Checked Exception
     * try {
     * // Simulating an exception
     * checkAge(16); // This will throw an Exception
     * } catch (Exception e) {
     * System.out.println("Caught an exception: " + e.getMessage());
     * } finally {
     * System.out.println("This block always executes.");
     * }
     * }
     */

    // Custom Exception class
    /*
     * public static class CustomException extends Exception { // it extends
     * Exception to create a checked exception
     * public CustomException(String message) {
     * // Constructor that takes a exception message
     * super(message);
     * }
     * 
     * public String toString() { // toString method is used to provide a string
     * representation of the exception
     * // Override toString method to provide custom exception message
     * return "CustomException: " + getMessage();
     * }
     * 
     * // Defining a method that throws the custom exception
     * public static void riskyMethod() throws CustomException {
     * // Simulating a condition that causes the exception
     * boolean errorCondition = true; // Change this to false to avoid exception
     * if (errorCondition) {
     * throw new CustomException("Something went wrong in riskyMethod");
     * }
     * }
     * }
     * 
     * public static void main(String[] args) {
     * // Using the custom exception
     * try {
     * CustomException.riskyMethod(); // This will throw CustomException
     * } catch (CustomException e) {
     * System.out.println("Caught a custom exception: " + e);
     * } finally {
     * System.out.println("This block always executes.");
     * }
     * }
     */

    // Input and Output Streams

    // Byte Streams

    public static void main(String[] args) {
        // Using FileInputStream and FileOutputStream
        // here we use try with resources to automatically close the streams
        try (FileInputStream fis = new FileInputStream("input.txt");
                FileOutputStream fos = new FileOutputStream("output.txt")) {
            int data;
            while ((data = fis.read()) != -1) {
                fos.write(data);
            }
            System.out.println("File copied successfully.");
        } catch (IOException e) {
            e.printStackTrace();
            System.out.println("An IOException occurred: " + e.getMessage());
        } finally {
            System.out.println("File operations completed.");
        }

        // Character strems
        // public static void main(String[] args) {
        try (FileReader fr = new FileReader("input.txt");
                FileWriter fw = new FileWriter("output.txt")) {
            int Character;
            while ((Character = fr.read()) != -1) {
                fw.write(Character);
            }
            System.out.println("Filed copied Successful");
        } catch (IOException e) {
            e.printStackTrace();
            System.out.println("An IOException Occurred" + e.getMessage());
        } finally {
            System.out.println("This Block is executed");
        }
    }

}