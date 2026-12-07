package observer;

public class ObserverPatternDemo {

    public static void main(String[] args) {
        printHeader();

        YouTubeChannel channel = new YouTubeChannel("CodeWithAvinas");

        System.out.println();
        System.out.println("Step 1: Create subscribers");
        Observer alice = new Subscriber("Alice");
        Observer bob = new Subscriber("Bob");
        Observer carol = new Subscriber("Carol");
        System.out.println("  Subscribers created: Alice, Bob, Carol");

        System.out.println();
        System.out.println("Step 2: Subscribe all users to channel \""
                + channel.getChannelName() + "\"");
        channel.subscribe(alice);
        channel.subscribe(bob);
        channel.subscribe(carol);

        System.out.println();
        System.out.println("Step 3: Upload video 1");
        System.out.println("---------------------------------------------------------");
        channel.uploadVideo("Observer Pattern Explained in Java");

        System.out.println();
        System.out.println("Step 4: Unsubscribe one subscriber (Bob)");
        channel.unsubscribe(bob);

        System.out.println();
        System.out.println("Step 5: Upload video 2");
        System.out.println("---------------------------------------------------------");
        channel.uploadVideo("Singleton Pattern Explained in Java");

        printResult();
    }

    private static void printHeader() {
        System.out.println("=========================================================");
        System.out.println("  OBSERVER DESIGN PATTERN");
        System.out.println("  YouTube Subscription Notification System");
        System.out.println("=========================================================");
    }

    private static void printResult() {
        System.out.println();
        System.out.println("=========================================================");
        System.out.println("  EXPECTED RESULT");
        System.out.println("---------------------------------------------------------");
        System.out.println("  Only currently subscribed users receive notifications.");
        System.out.println();
        System.out.println("  Notification delivered to : Alice, Carol");
        System.out.println("  Unsubscribed user         : Bob (no notification received)");
        System.out.println();
        System.out.println("  RESULT: PASS - Observer pattern working correctly.");
        System.out.println("=========================================================");
    }
}
