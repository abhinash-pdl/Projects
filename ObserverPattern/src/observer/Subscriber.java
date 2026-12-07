package observer;

public class Subscriber implements Observer {

    private final String name;

    public Subscriber(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    @Override
    public void update(String channelName, String videoTitle) {
        System.out.println("  -> " + name + " received notification: "
                + channelName + " uploaded \"" + videoTitle + "\"");
    }

    @Override
    public String toString() {
        return name;
    }
}
