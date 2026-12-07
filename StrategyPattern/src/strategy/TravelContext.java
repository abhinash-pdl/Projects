package strategy;

public class TravelContext {

    private TravelStrategy strategy;

    public void setStrategy(TravelStrategy strategy) {
        this.strategy = strategy;
    }

    public TravelStrategy getStrategy() {
        return strategy;
    }

    public void executeTravel() {
        if (strategy == null) {
            System.out.println("  No transportation method has been selected yet.");
            return;
        }
        System.out.println();
        System.out.println("---------------------------------------------------------");
        System.out.println("  Selected Transportation Method : " + strategy.getMethodName());
        System.out.println("---------------------------------------------------------");
        strategy.travel();
        System.out.println("  Travel completed successfully.");
        System.out.println("---------------------------------------------------------");
    }
}
