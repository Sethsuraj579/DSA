// Encapsulation Example
class Employee {
    private String name;
    private int age;

    // Constructor
    public Employee(String name, int age) {
        this.name = name;
        this.age = age;
    }

    // Getter for name
    public String getName() {
        return name;
    }

    // Setter for name
    public void setName(String name) {
        this.name = name;
    }

    // Getter for age
    public int getAge() {
        return age;
    }

    // Setter for age
    public void setAge(int age) {
        if (age > 0) {
            this.age = age;
        } else {
            System.out.println("Age must be positive.");
        }
    }
}

// Main class to demonstrate encapsulation
public class example2 {
    public static void main(String[] args) {
        Employee emp = new Employee("John Doe", 30);

        // Accessing properties using getters
        System.out.println("Name: " + emp.getName());
        System.out.println("Age: " + emp.getAge());

        // Modifying properties using setters
        emp.setName("Jane Doe");
        emp.setAge(25);

        // Display updated properties
        System.out.println("Updated Name: " + emp.getName());
        System.out.println("Updated Age: " + emp.getAge());

        // Attempt to set an invalid age
        emp.setAge(-5); // This will trigger the validation message
    }
}
