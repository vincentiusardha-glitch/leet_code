"""
815. Bus Routes

Buses loop through their listed stops. Minimize buses boarded from source to target or return -1 if unreachable.

Example 1:
Input: [[1,2,7],[3,6,7]],1,6
Output: 2

Example 2:
Input: [[1,2],[3,4]],1,4
Output: -1

Explanation:
Transfer at 7 to reach 6. Disconnected routes have no transfer point.

Constraints:
    At most 500 routes and 100000 total stop entries. Stop IDs below 10^6.
"""
