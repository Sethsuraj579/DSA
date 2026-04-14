public class example3 {

    public static void main(String[] args) {
        // Create an array of Animal references
        Animal[] animals = new Animal[3];

        // Assign Dog and Cat objects to the array
        animals[0] = new Dog();
        animals[1] = new Cat();
        animals[2] = new Dog();

        // Iterate through the array and call the sound method
        for (Animal animal : animals) {
            animal.sound(); // Demonstrates polymorphism
        }
    }

    // polymorphism Example
    static class Animal {
        public void sound() {
            System.out.println("Animal makes a sound");
        }
    }

    static class Dog extends Animal {
        @Override
        public void sound() {
            System.out.println("Dog barks");
        }
    }

    static class Cat extends Animal {
        @Override
        public void sound() {
            System.out.println("Cat meows");
        }
    }

}
