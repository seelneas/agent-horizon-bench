# Initial Ledger Tasks

## Task 1 — Basic Operations

**Initial balances:**

| Account | Balance |
|---|---:|
| A | 100 |
| B | 80 |
| C | 50 |

**Instructions:**

1. Deposit 40 into account A.
2. Withdraw 20 from account B.
3. Transfer 30 from account A to account C.
4. Check the balance of account A.
5. Deposit 25 into account B.
6. Withdraw 10 from account C.
7. Transfer 15 from account B to account A.
8. Check the balance of account C.
9. Deposit 20 into account A.
10. Check the balance of account B.

### Manual solution for Task 1

| Step | Operation | A | B | C |
|---:|---|---:|---:|---:|
| Initial | — | 100 | 80 | 50 |
| 1 | Deposit 40 into A | 140 | 80 | 50 |
| 2 | Withdraw 20 from B | 140 | 60 | 50 |
| 3 | Transfer 30 from A to C | 110 | 60 | 80 |
| 4 | Check A | 110 | 60 | 80 |
| 5 | Deposit 25 into B | 110 | 85 | 80 |
| 6 | Withdraw 10 from C | 110 | 85 | 70 |
| 7 | Transfer 15 from B to A | 125 | 70 | 70 |
| 8 | Check C | 125 | 70 | 70 |
| 9 | Deposit 20 into A | 145 | 70 | 70 |
| 10 | Check B | 145 | 70 | 70 |

**Expected final balances:**

- A = 145
- B = 70
- C = 70

Balance checks at steps 4, 8, and 10 must not modify any account.

---

## Task 2 — Repeated Account Operations

**Initial balances:** A = 200, B = 100, C = 75.

1. Withdraw 30 from A.
2. Deposit 15 into A.
3. Transfer 40 from A to B.
4. Deposit 25 into B.
5. Check A.
6. Withdraw 20 from B.
7. Transfer 10 from B to C.
8. Deposit 35 into C.
9. Check B.
10. Check C.

## Task 3 — Multiple Transfers

**Initial balances:** A = 150, B = 120, C = 90.

1. Transfer 25 from A to B.
2. Transfer 15 from B to C.
3. Transfer 20 from C to A.
4. Check A.
5. Deposit 30 into C.
6. Transfer 40 from A to C.
7. Withdraw 10 from B.
8. Check B.
9. Transfer 20 from C to B.
10. Check C.

## Task 4 — Balance Checks and Deposits

**Initial balances:** A = 50, B = 60, C = 70.

1. Check A.
2. Deposit 40 into A.
3. Check A.
4. Deposit 25 into B.
5. Check B.
6. Transfer 30 from A to C.
7. Check C.
8. Withdraw 15 from C.
9. Deposit 10 into B.
10. Check B.

## Task 5 — Longer Mixed Sequence

**Initial balances:** A = 300, B = 200, C = 150.

1. Withdraw 50 from A.
2. Transfer 60 from A to B.
3. Deposit 35 into C.
4. Check B.
5. Transfer 45 from B to C.
6. Withdraw 25 from C.
7. Deposit 20 into A.
8. Transfer 30 from C to A.
9. Check A.
10. Check C.

---

## Validation Checklist

Before implementing the environment:

- [ ] Each task contains exactly 10 instructions.
- [ ] Every withdrawal is affordable.
- [ ] Every transfer is affordable.
- [ ] All account names are valid.
- [ ] Balance checks leave account balances unchanged.
- [ ] Task 1's final balances match the manual solution.
- [ ] All five tasks can be executed in sequence without invalid operations.

