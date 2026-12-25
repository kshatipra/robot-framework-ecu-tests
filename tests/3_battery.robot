*** Settings ***
Documentation     A weak battery must not leave the window in an undefined state.
Library           ../WindowLibrary.py    ${PINCH_PROTECTION}

*** Variables ***
${PINCH_PROTECTION}    ${True}

*** Test Cases ***
The Limit Is 9 Volts
    [Tags]    REQ-6
    [Template]    With ${voltage} Volts The Window Ends At ${position} Percent
    8.9     0
    9.0     25
    12.0    25

A Low Battery Is Reported
    [Tags]    REQ-6
    Given The battery has 7 volts
    When The open button is held for 1 seconds
    Then The fault code should be LOW_VOLTAGE

*** Keywords ***
With ${voltage} Volts The Window Ends At ${position} Percent
    The window is 0 percent open
    The battery has ${voltage} volts
    The open button is held for 1 seconds
    The window should be ${position} percent open
