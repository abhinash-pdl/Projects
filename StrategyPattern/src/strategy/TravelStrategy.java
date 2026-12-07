package strategy;

public interface TravelStrategy {

    void travel();

    default String getMethodName() {
        return getClass().getSimpleName().replace("Travel", "");
    }
}
