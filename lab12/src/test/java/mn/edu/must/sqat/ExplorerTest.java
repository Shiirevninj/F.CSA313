package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static mn.edu.must.sqat.GumballMachine.State.*;

class ExplorerTest {

    private static final String[] EVENTS = {
        "insertCoin", "ejectCoin", "turnCrank", "refill(2)"
    };

    private int checked = 0;
    private int violations = 0;
    private String firstCounterexample = null;

    private void apply(GumballMachine m, String event) {
        switch (event) {
            case "insertCoin" -> m.insertCoin();
            case "ejectCoin" -> m.ejectCoin();
            case "turnCrank" -> m.turnCrank();
            case "refill(2)" -> m.refill(2);
        }
    }

    private void explore(int initial, int depth, List<String> sequence) {
        if (sequence.size() == depth) {
            GumballMachine m = new GumballMachine(initial);

            for (String event : sequence) {
                apply(m, event);
            }

            checked++;

            List<String> broken = new ArrayList<>();

            if (m.getGumballs() < 0)
                broken.add("I1");

            if ((m.getState() == SOLD_OUT) != (m.getGumballs() == 0))
                broken.add("I2");

            if (m.hasCoin() != (m.getState() == READY))
                broken.add("I3");

            if (!broken.isEmpty()) {
                violations++;

                if (firstCounterexample == null) {
                    firstCounterexample =
                        "Initial gumballs: " + initial
                        + "\nSequence: " + sequence
                        + "\nDepth: " + depth
                        + "\nViolated invariants: " + broken
                        + "\nState: " + m.getState()
                        + "\nGumballs: " + m.getGumballs()
                        + "\nHas coin: " + m.hasCoin()
                        + "\nDispensed: " + m.getDispensed();
                }
            }

            return;
        }

        for (String event : EVENTS) {
            sequence.add(event);
            explore(initial, depth, sequence);
            sequence.remove(sequence.size() - 1);
        }
    }

    @Test
    void checkAllSequencesUpToDepthFive() {
        for (int depth = 0; depth <= 5; depth++) {
            for (int initial : new int[]{0, 1, 3}) {
                explore(initial, depth, new ArrayList<>());
            }
        }

        System.out.println("=== BOUNDED MODEL CHECKER ===");
        System.out.println("Maximum depth: 5");
        System.out.println("Checked sequences: " + checked);
        System.out.println("Violating sequences: " + violations);

        if (firstCounterexample != null) {
            System.out.println("Shortest counterexample:");
            System.out.println(firstCounterexample);
        } else {
            System.out.println("No invariant violations found.");
        }

        assertEquals(4095, checked, "Incomplete exploration");
        assertEquals(0, violations, firstCounterexample);
    }
}
