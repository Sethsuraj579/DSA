// A simple definition for a DVD.
public class DVD {
    public String name;
    public int releaseYear;
    public String director;

    public static DVD[] dvdcollection = new DVD[5]; // Array to hold DVD objects

    public DVD(String name, int releaseYear, String director) { // Constructor to initialize DVD object
        this.name = name;
        this.releaseYear = releaseYear;
        this.director = director;
    }

    public String toString() { // Method to return a string representation of the DVD object
        return this.name + ", directed by " + this.director + ", released in " + this.releaseYear;
    }

    public String getName() {
        return this.name;
    }

    public int getReleaseYear() {
        return this.releaseYear;
    }

    public String getDirector() {
        return this.director;
    }

    public static void main(String[] args) { // Main method to test the DVD class
        DVD dvd1 = new DVD("Inception", 2010, "Christopher Nolan");
        dvdcollection[0] = dvd1;
        System.out.println(dvdcollection[1]);
        System.out.println(dvd1.toString());
        DVD dvd11 = new DVD("Lion King", 1994, "Roger Allers and Rob Minkoff");
        dvdcollection[3] = dvd11;
        System.out.println(dvd11.toString());
        System.out.println(dvdcollection[4]);
        System.out.println(dvdcollection[3]);
    }
}
