*** Settings ***
Documentation     Opening and closing with the button.
Library           ../WindowLibrary.py    ${PINCH_PROTECTION}

*** Variables ***
${PINCH_PROTECTION}    ${True}

*** Test Cases ***
Holding The Button Opens The Window
    [Tags]    REQ-1
    Given The window is 0 percent open
    When The open button is held for 2 seconds
    Then The window should be 50 percent open
    And The motor should be opening

Releasing The Button Stops The Window
    [Tags]    REQ-1
    Given The window is 0 percent open
    When The open button is held for 1 seconds
    And The button is released
    And 2 seconds pass
    Then The window should be 25 percent open
    And The motor should be off

The Motor Stops At Both Ends
    [Tags]    REQ-2
    [Template]    Holding ${button} For Six Seconds Ends At ${position} Percent
    open     100
    close    0

Nothing Moves When The Ignition Is Off
    [Tags]    REQ-3
    Given The window is 50 percent open
    And The ignition is off
    When The close button is held for 2 seconds
    Then The window should be 50 percent open

*** Keywords ***
Holding ${button} For Six Seconds Ends At ${position} Percent
    The window is 50 percent open
    The ${button} button is held for 6 seconds
    The window should be ${position} percent open
    The motor should be off
