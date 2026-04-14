
import java.lang.Thread;
import java.lang.Runnable;

// Creating Thread using Thread class
class MyThread extends Thread {

    public void run() {
        System.out.println("The Thread " + getName() + " is Running");
    }
}

public class Tru {
    public static void main(String[] args) {
        MyThread mt = new MyThread();
        MyThread mr = new MyThread();
        mt.setName("Thread-1");
        mt.setPriority(Thread.MIN_PRIORITY);
        mr.setName("Thread-3");
        mr.setPriority(6);
        MyRun m1 = new MyRun();
        MyRun m2 = new MyRun();
        Thread tr = new Thread(m1);
        Thread tp = new Thread(m2);
        tr.setName("Thread-2");
        tr.setPriority(Thread.NORM_PRIORITY);
        tp.setName("Thread-4");
        tp.setPriority(8);
        mr.start();
        mt.start();
        tr.start();
        tp.start();
    }
}

// Creating thread using Runnable Interface
class MyRun implements Runnable {
    public void run() {
        System.out.println("Thread " + Thread.currentThread().getName() + " is running");
    }
}
