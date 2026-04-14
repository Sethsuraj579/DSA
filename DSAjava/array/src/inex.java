interface inex2 {
    // Abstract method
    void display();
}

// Another interface extending the first interface
interface inex3 extends inex2 {
    // Default method
    default void show() {
        System.out.println("Default method in interface inex");
    }
}

// Concrete class implementing the interface
class InexImpl implements inex3 {
    // Implementing the abstract method
    public void display() {
        System.out.println("Display method in class inex");
    }

    // Overriding the default method
    @Override
    public void show() {
        System.out.println("Overridden default method in class inex");
    }
}

// Main class to demonstrate the use of interfaces
public class inex {
    public static void main(String[] args) {
        InexImpl obj = new InexImpl();
        obj.display(); // Outputs: Display method in class inex
        obj.show(); // Outputs: Overridden default method in class inex
    }
}
