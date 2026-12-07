package observer;

import java.util.ArrayList;
import java.util.List;

public class YouTubeChannel {

    private final String channelName;
    private final List<Observer> subscribers;

    public YouTubeChannel(String channelName) {
        this.channelName = channelName;
        this.subscribers = new ArrayList<>();
    }

    public String getChannelName() {
        return channelName;
    }

    public void subscribe(Observer observer) {
        if (observer == null) {
            return;
        }
        if (subscribers.contains(observer)) {
            System.out.println("  " + observer + " is already subscribed to "
                    + channelName);
            return;
        }
        subscribers.add(observer);
        System.out.println("  " + observer + " subscribed to " + channelName);
    }

    public void unsubscribe(Observer observer) {
        if (observer != null && subscribers.remove(observer)) {
            System.out.println("  " + observer + " unsubscribed from "
                    + channelName);
        } else {
            System.out.println("  Cannot unsubscribe: the observer is not subscribed to "
                    + channelName);
        }
    }

    public void notifySubscribers(String videoTitle) {
        System.out.println("  Sending notifications to " + subscribers.size()
                + " subscriber(s)...");

        for (Observer observer : new ArrayList<>(subscribers)) {
            observer.update(channelName, videoTitle);
        }
    }

    public void uploadVideo(String videoTitle) {
        System.out.println("  [" + channelName + "] New video uploaded: \""
                + videoTitle + "\"");
        notifySubscribers(videoTitle);
    }
}
