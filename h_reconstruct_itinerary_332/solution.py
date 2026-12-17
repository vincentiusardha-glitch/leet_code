from collections import Counter, defaultdict, deque


class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        flights = defaultdict(list)
        for origin, dest in sorted(tickets, reverse=True):
            flights[origin].append(dest)
        stack = ["JFK"]
        route = []
        while stack:
            choices = flights[stack[-1]]
            if choices:
                stack.append(choices.pop())
            else:
                route.append(stack.pop())
        return route[::-1]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.findItinerary([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]) == [
            "JFK",
            "NRT",
            "JFK",
            "KUL",
        ]
        assert self.findItinerary([["JFK", "LAX"]]) == ["JFK", "LAX"]
        assert self.findItinerary([["JFK", "AAA"], ["AAA", "JFK"], ["JFK", "AAA"]]) == [
            "JFK",
            "AAA",
            "JFK",
            "AAA",
        ]
