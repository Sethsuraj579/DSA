public class simple {
    // counting the number of objects created
    static int count = 0;

    // constructor

    public simple() {
        count++;
        System.out.println("Object created. Total objects: " + count);
    }

    // static method to get the count of objects
    public static int getCount() {
        return count;
    }

    void display() {
        System.out.println("This is a simple class object.");
    }

    // wrapper class
    public static void main(String[] args) {
        /*
         * int num = 1000;
         * Integer num1 = Integer.valueOf(num); // Autoboxing: converting primitive to
         * wrapper class
         * int num3 = num1.intValue(); // Unboxing: converting wrapper class to
         * primitive
         * // Integer num2 = new Integer(num); // Deprecated way of autoboxing
         * System.out.println("num1: " + num1);
         * System.out.println("num3: " + num3);
         */
        // Autoboxing and Unboxing

        simple obj1 = new simple(); // Create first object
        simple obj2 = new simple(); // Create second object
        simple obj3 = new simple(); // Create third object
        System.out.println("Total objects created: " + simple.getCount()); // Get the count of objects
        obj1.display(); // Call the display method on obj1
        obj2.display(); // Call the display method on obj2
        obj3.display(); // Call the display method on obj3
    }
}
