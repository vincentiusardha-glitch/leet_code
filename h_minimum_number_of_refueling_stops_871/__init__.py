"""
871. Minimum Number of Refueling Stops

A car spends one fuel unit per mile. At sorted stations [position,fuel] it may take all available fuel. Return the fewest stops to reach target or -1.

Example 1:
Input: 100,10,[[10,60],[20,30],[30,30],[60,40]]
Output: 2

Example 2:
Input: 100,1,[[10,100]]
Output: -1

Explanation:
Stops at 10 and 60 supply 100 extra miles. The first station in the second case is unreachable.

Constraints:
    Up to 500 stations. Positive target, startFuel and fuel amounts up to 10^9. Stations precede target.
"""
