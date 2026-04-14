import java.util.Scanner;

// declaring an array 
public class array {
    Scanner let = new Scanner(System.in);

    int[] square(int n) {
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = let.nextInt();
            arr[i] *= arr[i]; // Square the number
        }
        return arr;
    }

    int[] cube(int n) {
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = let.nextInt();
            arr[i] *= arr[i] * arr[i]; // Cube the number
        }
        return arr;
    }

    public static void main(String[] args) {
        array obj = new array();
        System.out.println("Squaring of numbers");
        System.out.println("Enter the number of elements for squares:");
        int n = obj.let.nextInt();
        System.out.println("Enter the elements"); // Read the number of elements for squares
        int[] squares = obj.square(n);
        System.out.println("Square of numbers:");
        // Print squares
        for (int square : squares) {
            System.out.println(square);
        }
        System.out.println("\nCubing of numbers:");
        System.out.println("Enter the number of elements for cubes:");
        int m = obj.let.nextInt();
        System.out.println("Enter the elements"); // Read the number of elements for cubes
        int[] cubes = obj.cube(m);
        System.out.println("Cube of numbers:");
        // Print cubes
        for (int cube : cubes) {
            System.out.println(cube);
        }
    }
}
