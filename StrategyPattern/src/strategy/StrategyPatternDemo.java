package strategy;

import java.util.Scanner;

public class StrategyPatternDemo {

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        TravelContext context = new TravelContext();

        printHeader();
        System.out.println();

        boolean running = true;
        while (running) {
            printMenu();
            int choice = readChoice(scanner);

            switch (choice) {
                case 1 -> {
                    context.setStrategy(new BusTravel());
                    context.executeTravel();
                }
                case 2 -> {
                    context.setStrategy(new CarTravel());
                    context.executeTravel();
                }
                case 3 -> {
                    context.setStrategy(new AirplaneTravel());
                    context.executeTravel();
                }
                case 4 -> {
                    running = false;
                    System.out.println();
                    System.out.println("=========================================================");
                    System.out.println("  Program finished. Thank you!");
                    System.out.println("=========================================================");
                }
                default -> System.out.println(
                        "  Invalid choice. Please enter a number between 1 and 4.");
            }
            System.out.println();
        }

        scanner.close();
    }

    private static void printHeader() {
        System.out.println("=========================================================");
        System.out.println("  STRATEGY DESIGN PATTERN");
        System.out.println("  Transportation Strategy System");
        System.out.println("  Route: Kathmandu -> Pokhara");
        System.out.println("=========================================================");
    }

    private static void printMenu() {
        System.out.println("Choose your preferred transportation method:");
        System.out.println("  1. Bus");
        System.out.println("  2. Car");
        System.out.println("  3. Airplane");
        System.out.println("  4. Exit");
    }

    private static int readChoice(Scanner scanner) {
        System.out.print("Enter your choice (1-4): ");
        while (!scanner.hasNextInt()) {
            String invalid = scanner.next();
            System.out.println("  \"" + invalid + "\" is not a valid number.");
            System.out.print("Enter your choice (1-4): ");
        }
        return scanner.nextInt();
    }
}
