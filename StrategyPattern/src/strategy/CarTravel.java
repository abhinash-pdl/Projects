package strategy;

public class CarTravel implements TravelStrategy {

    @Override
    public void travel() {
        System.out.println("  Travelling from Kathmandu to Pokhara by Car.");
        System.out.println("    Route      : Prithvi Highway (about 200 km)");
        System.out.println("    Duration   : 6 - 7 hours");
        System.out.println("    Cost       : Rs. 2,500 - Rs. 3,000 (fuel)");
        System.out.println("    Highlights : Flexible schedule and freedom to stop anywhere.");
    }
}
