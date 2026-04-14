public class SI {
    public static void main(String[] args) {
        // Create a scanner object to read input from the console
        java.util.Scanner scanner = new java.util.Scanner(System.in);

        System.out.print("Enter your input: \n");
        double Principle;
        double insterest;
        double rate;
        /* Do the computataion */
        System.out.println("Enter the principle amount");
        Principle = scanner.nextDouble();
        System.out.println("Enter the rate of interest");
        rate = scanner.nextDouble();

        insterest = (Principle * rate) / 100;
        Principle = Principle + insterest;
        // Print the result to the console
        System.out.println("The value of investment after 1 year is $ " + Principle);
        System.out.println("The interest earned is $ " + insterest);

        scanner.close(); // Close the scanner object to free up resources

    }
}