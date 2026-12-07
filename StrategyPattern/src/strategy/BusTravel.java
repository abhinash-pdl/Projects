package strategy;

public class BusTravel implements TravelStrategy {

    @Override
    public void travel() {
        System.out.println("  Travelling from Kathmandu to Pokhara by Bus.");
        System.out.println("    Route      : Prithvi Highway (about 200 km)");
        System.out.println("    Duration   : 7 - 8 hours");
        System.out.println("    Fare       : Rs. 1,200 (tourist bus)");
        System.out.println("    Highlights : Rivers, hills and tea stops along the highway.");
    }
}
