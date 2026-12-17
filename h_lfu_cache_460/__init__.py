"""
460. LFU Cache

Implement a bounded least-frequently-used cache. Reads and updates increase frequency. Evict the least recently used key among ties. Missing reads return -1.

Example 1:
Input: capacity 2, put(1,1), put(2,2), get(1), put(3,3), get(2)
Output: -1

Example 2:
Input: capacity 1, put(1,1), put(2,2), get(2)
Output: 2

Explanation:
Reading key 1 protects it from the first eviction. With equal frequencies the older key goes first.

Constraints:
    Capacity up to 10000, up to 200000 operations, keys from 0 to 100000 and values from 0 to 10^9.
"""
