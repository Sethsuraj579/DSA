
//inhertance 
public class example {
    public static void main(String args[]) {
        // Create an instance of the Dog class
        Dog myDog = new Dog();

        // Call methods from the Dog class
        myDog.bark();
        myDog.eat();

        // Call method from the Animal class
        myDog.sleep();
    }

    static class Animal {
        void sleep() {
            System.out.println("The animal is sleeping.");
        }
    }

    static class Dog extends Animal {
        void bark() {
            System.out.println("The dog barks.");
        }

        void eat() {
            System.out.println("The dog is eating.");
        }
    }

}
