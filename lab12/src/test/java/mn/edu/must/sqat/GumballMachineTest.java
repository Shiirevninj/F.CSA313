package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static mn.edu.must.sqat.GumballMachine.State.*;

class GumballMachineTest {

    private void check(GumballMachine m,
                       GumballMachine.State state,
                       int gumballs, int dispensed) {
        assertEquals(state, m.getState());
        assertEquals(gumballs, m.getGumballs());
        assertEquals(dispensed, m.getDispensed());
    }

    // Эхлэлийн төлөвүүд

    @Test
    void initialToIdle() {
        GumballMachine m = new GumballMachine(3);
        check(m, IDLE, 3, 0);
    }

    @Test
    void initialToSoldOut() {
        GumballMachine m = new GumballMachine(0);
        check(m, SOLD_OUT, 0, 0);
    }

    // IDLE төлөвийн шилжилтүүд

    @Test
    void idleInsertCoinToReady() {
        GumballMachine m = new GumballMachine(3);
        assertTrue(m.insertCoin());
        check(m, READY, 3, 0);
    }

    @Test
    void idleEjectCoinIgnored() {
        GumballMachine m = new GumballMachine(3);
        assertFalse(m.ejectCoin());
        check(m, IDLE, 3, 0);
    }

    @Test
    void idleTurnCrankIgnored() {
        GumballMachine m = new GumballMachine(3);
        assertFalse(m.turnCrank());
        check(m, IDLE, 3, 0);
    }

    @Test
    void idleRefillStaysIdle() {
        GumballMachine m = new GumballMachine(3);
        assertTrue(m.refill(2));
        check(m, IDLE, 5, 0);
    }

    // READY төлөвийн шилжилтүүд

    @Test
    void readyInsertCoinIgnored() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();
        assertFalse(m.insertCoin());
        check(m, READY, 3, 0);
    }

    @Test
    void readyEjectCoinToIdle() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();
        assertTrue(m.ejectCoin());
        check(m, IDLE, 3, 0);
    }

    @Test
    void readyTurnCrankToIdle() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();
        assertTrue(m.turnCrank());
        check(m, IDLE, 2, 1);
    }

    @Test
    void readyTurnCrankToSoldOut() {
        GumballMachine m = new GumballMachine(1);
        m.insertCoin();
        assertTrue(m.turnCrank());
        check(m, SOLD_OUT, 0, 1);
    }

    @Test
    void readyRefillStaysReady() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();
        assertTrue(m.refill(2));
        check(m, READY, 5, 0);
    }

    // SOLD_OUT төлөвийн шилжилтүүд

    @Test
    void soldOutInsertCoinIgnored() {
        GumballMachine m = new GumballMachine(0);
        assertFalse(m.insertCoin());
        check(m, SOLD_OUT, 0, 0);
    }

    @Test
    void soldOutEjectCoinIgnored() {
        GumballMachine m = new GumballMachine(0);
        assertFalse(m.ejectCoin());
        check(m, SOLD_OUT, 0, 0);
    }

    @Test
    void soldOutTurnCrankIgnored() {
        GumballMachine m = new GumballMachine(0);
        assertFalse(m.turnCrank());
        check(m, SOLD_OUT, 0, 0);
    }

    @Test
    void soldOutRefillToIdle() {
        GumballMachine m = new GumballMachine(0);
        assertTrue(m.refill(2));
        check(m, IDLE, 2, 0);
    }

    // Буруу refill утга

    @Test
    void invalidRefillIgnored() {
        GumballMachine idle = new GumballMachine(3);
        GumballMachine ready = new GumballMachine(3);
        GumballMachine soldOut = new GumballMachine(0);
        ready.insertCoin();

        for (int n : new int[]{0, -1}) {
            assertFalse(idle.refill(n));
            assertFalse(ready.refill(n));
            assertFalse(soldOut.refill(n));

            check(idle, IDLE, 3, 0);
            check(ready, READY, 3, 0);
            check(soldOut, SOLD_OUT, 0, 0);
        }
    }

    @Test
    void regressionLastGumballClearsCoin() {
        GumballMachine m = new GumballMachine(1);

        assertTrue(m.insertCoin());
        assertTrue(m.turnCrank());

        assertEquals(SOLD_OUT, m.getState());
        assertEquals(0, m.getGumballs());
        assertEquals(1, m.getDispensed());
        assertFalse(m.hasCoin(),
            "Last gumball must clear the coin");
    }
}
