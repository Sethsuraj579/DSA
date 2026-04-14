// abstract class
abstract class Animal {
    abstract void sound();

    void sleep() {
        System.out.println("Sleeping...");
    }
}

// Concrete class extending the abstract class
class Dog extends Animal {
    void sound() {
        System.out.println("Bark");
    }
}

// Another concrete class extending the abstract class
class Cat extends Animal {
    void sound() {
        System.out.println("Meow");
    }
}

// Main class to demonstrate the use of abstract classes and methods
public class abex {
    public static void main(String[] args) {
        Animal myDog = new Dog();
        Animal myCat = new Cat();

        myDog.sound(); // Outputs: Bark
        myDog.sleep(); // Outputs: Sleeping...

        myCat.sound(); // Outputs: Meow
        myCat.sleep(); // Outputs: Sleeping...
    }
}
