package strategy;

public class AirplaneTravel implements TravelStrategy {

    @Override
    public void travel() {
        System.out.println("  Travelling from Kathmandu to Pokhara by Airplane.");
        System.out.println("    Route      : Tribhuvan International Airport -> Pokhara International Airport");
        System.out.println("    Duration   : 25 - 30 minutes");
        System.out.println("    Fare       : Rs. 5,000 - Rs. 9,000");
        System.out.println("    Highlights : Fastest option with mountain views on a clear day.");
    }
}
