/***************************************************************************************************
** 
** Problem : Traffic Light Signal
** Function: trafficLightSignal
** Description: Given a timer value, determine the corresponding traffic light signal.
** Parameters: timer (int): An integer representing the timer value.
** Returns: String: The traffic light signal corresponding to the timer value.
** Author: Ravne Sanyam Bhupendrakumar
** Date: 2026-Dec-27
**
***************************************************************************************************/

class Program15 
{
    public String trafficLightSignal(int timer)
    {
        if(timer == 0)
        {
            return "Green";
        }

        if(timer == 30)
        {
            return "Orange";
        }

        if(timer > 30 && timer <= 90)
        {
            return " red";
        }

        return "Invalid Timer";
    }
    public static void main(String[] A)
    {
        Program15 solver = new Program15();

        int[] testTimers = {0, 5, 30, 31, 60, 90, 91, 1000};

        for(int timer : testTimers)
        {
            System.out.println("timer=" + timer + " -> " + solver.trafficLightSignal(timer));
        }
    }    
}

/******************************************************************************************
**
** Input: An integer representing the timer value.
** Output: The traffic light signal corresponding to the timer value.
** Input Example: 0
** Output Example: Green
** Input Example: 30
** Output Example: Orange
** Input Example: 60    
** Output Example: Red
** 
********************************************************************************************/