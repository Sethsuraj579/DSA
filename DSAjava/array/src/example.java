// Hybrid inheritance example
// {
// mutilevel inhertance example
/*
 * class A {
 * A() {
 * System.out.println("Constructor of class A");
 * }
 * 
 * public void sleep() {
 * System.out.println("Class A is sleeping");
 * }
 * 
 * public void display() {
 * System.out.println("Class A");
 * }
 * }
 * 
 * class B extends A {
 * 
 * B() {
 * // Call the constructor of class A
 * super(); // This calls the constructor of class A
 * System.out.println("Constructor of class B");
 * }
 * 
 * public void eat() {
 * System.out.println("Class B is eating");
 * }
 * 
 * @Override
 * public void display() {
 * // Overriding the display method from class A
 * super.display(); // Call the display method from class A
 * System.out.println("Class B");
 * }
 * 
 * // Overloading
 * public void eat(String name) {
 * System.out.println("Class B is eating " + name);
 * }
 * }
 * 
 * class C extends B {
 * public void display() {
 * System.out.println("Class C");
 * }
 * }
 * 
 * // Hirerchical inheritance example
 * class D extends A {
 * public void display() {
 * System.out.println("Class D");
 * }
 * }
 * 
 * // }
 * public class example {
 * public static void main(String[] args) {
 * C obj = new C(); // Create an object of class C
 * D obj2 = new D(); // Create an object of class D
 * B obj3 = new B(); // Create an object of class B
 * // instanceof operator can be used to check the type of the object
 * /*
 * if (obj instanceof C) {
 * System.out.println("obj is an instance of class C");
 * }
 */
/*
 * obj3.display(); // Call the display method from class B
 * obj2.display(); // Call the display method from class D
 * obj2.sleep(); // Call the sleep method from class A
 * obj.display(); // Call the display method from class C
 * obj.sleep(); // Call the sleep method from class A
 * obj.eat();
 * obj.eat("Pizza"); // Call the overloaded eat method with a string argument
 * }
 * 
 * }
 */
