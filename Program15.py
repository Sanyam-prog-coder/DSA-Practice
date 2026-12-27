
#####################################################################################################
##
## Problem: Determine Traffic Light Color Based on Timer
## Function: traffic_light(self, timer: int) -> str
## Description: Given a timer value, determine the color of the traffic light. The traffic light
##              cycles through Green, Orange, and Red based on the timer value. The function returns
##              the corresponding color as a string.
## Parameters: timer (int): The timer value representing the elapsed time in seconds.
## Returns: str: The color of the traffic light ("Green", "Orange", "Red") or "Invalid timer value" 
##                for out-of-range values.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-27
##
#####################################################################################################

class Program15:
    def traffic_light(self, timer):
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid timer value"

def main() -> None:
    program = Program15()
    test_cases = [0, 5, 30, 31, 60, 90, 91, 1000]

    for timer in test_cases:
        print(f"timer={timer} -> {program.traffic_light(timer)}")

if __name__ == "__main__":
    main()

#####################################################################################################
##
## Input: The program takes an integer input representing the timer value.
## Output: The program outputs the corresponding traffic light color based on the timer value.
## Input: 0
## Output: Green
## Input: 5
## Output: Invalid timer value
## Input: 30
## Output: Orange
## Input: 31
## Output: Red
## Input: 60
## Output: Red
## Input: 90
## Output: Red
## Input: 91
## Output: Invalid timer value
## Input: 1000
## Output: Invalid timer value
##
#####################################################################################################