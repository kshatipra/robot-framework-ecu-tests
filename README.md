# ECU tests with Robot Framework

Automated tests for a car window, written so that someone who doesn't program can read them too. The control unit (ECU) is simulated in Python.

One of the tests:

```
The Window Opens Again When Something Is In The Way
    [Tags]    REQ-4    safety
    Given The window is 60 percent open
    And Something is in the way at 40 percent
    When The close button is held for 3 seconds
    Then The window should be 60 percent open
    And The fault code should be PINCH
```

## Run it

Needs Python 3.12 or newer.

```
pip install -r requirements.txt
robot --outputdir results tests
```

Then open `results/report.html` in a browser. To run only the safety tests, add `--include safety`.

It is worth seeing the tests fail once. This switches the pinch protection of the ECU off:

```
robot --outputdir results --variable PINCH_PROTECTION:False tests
```

4 of the 11 tests fail then. GitHub Actions does this on every push too, to be sure that the safety tests really notice a missing protection.

## What is tested

| Tag | Requirement |
|---|---|
| REQ-1 | The window moves only while the button is held. |
| REQ-2 | The motor switches off at both ends. |
| REQ-3 | Nothing moves when the ignition is off. |
| REQ-4 | If something is in the way, the window opens again by 20 percent. |
| REQ-5 | After that it closes only when the button is released and pressed again. |
| REQ-6 | Below 9 volts the motor stays off and a fault is stored. |

The requirements are made up for this project.

## The code

- `tests/`: the test cases
- `WindowLibrary.py`: connects the sentences in the tests to Python
- `ecu/window.py`: the simulated ECU. It notices an obstacle by the motor current, which rises when the window pushes against something.

The time is simulated too, so "3 seconds pass" takes almost no time.

## Limits

The ECU is a simplified Python class. In a real project the same test cases could stay, but `WindowLibrary.py` would talk to real hardware or to a test bench.
