*** Settings ***
Documentation     The window must not hurt anyone.
Library           ../WindowLibrary.py    ${PINCH_PROTECTION}

*** Variables ***
${PINCH_PROTECTION}    ${True}

*** Test Cases ***
The Window Opens Again When Something Is In The Way
    [Tags]    REQ-4    safety
    Given The window is 60 percent open
    And Something is in the way at 40 percent
    When The close button is held for 3 seconds
    Then The window should be 60 percent open
    And The fault code should be PINCH

It Works At Any Position
    [Tags]    REQ-4    safety
    [Template]    An Obstacle At ${position} Percent Leaves The Window ${end} Percent Open
    5     25
    50    70
    90    100

The Window Does Not Close Again While The Button Is Still Held
    [Tags]    REQ-5    safety
    Given The window is 60 percent open
    And Something is in the way at 40 percent
    When The close button is held for 3 seconds
    And The way is free again
    And 5 seconds pass
    Then The window should be 60 percent open
    And The motor should be off

The Window Can Be Closed After The Button Was Released
    [Tags]    REQ-5
    Given The window is 60 percent open
    And Something is in the way at 40 percent
    When The close button is held for 3 seconds
    And The button is released
    And The way is free again
    And The close button is held for 3 seconds
    Then The window should be 0 percent open

Switching Off The Ignition Does Not Stop The Window From Backing Off
    [Tags]    REQ-4    safety
    Given The window is 41 percent open
    And Something is in the way at 40 percent
    When The close button is held for 0.2 seconds
    And The ignition is off
    And 2 seconds pass
    Then The window should be 60 percent open

*** Keywords ***
An Obstacle At ${position} Percent Leaves The Window ${end} Percent Open
    The window is 100 percent open
    Something is in the way at ${position} percent
    The close button is held for 6 seconds
    The window should be ${end} percent open
    # All rows of a template use the same ECU, so the next one needs a released button.
    The button is released
