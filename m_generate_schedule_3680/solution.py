# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3680.Generate%20Schedule


class Solution:
    def generateSchedule(self, n: int) -> list[list[int]]:
        if n < 5:
            return []
        schedule = []
        if n == 5:
            for d in range(1, n):
                start = next(i for i in range(n) if not schedule or
                             not set(schedule[-1]).intersection((i, (i + d) % n)))
                for j in range(n):
                    a = (start + 2 * d * j) % n
                    schedule.append([a, (a + d) % n])
            return schedule
        teams = list(range(n + n % 2))
        for reverse in (False, True):
            for _ in range(len(teams) - 1):
                games = []
                for i in range(len(teams) // 2):
                    a, b = teams[i], teams[-1 - i]
                    if max(a, b) < n:
                        games.append([b, a] if reverse else [a, b])
                if schedule:
                    j = next(i for i, game in enumerate(games) if set(game).isdisjoint(schedule[-1]))
                    games[0], games[j] = games[j], games[0]
                schedule.extend(games)
                teams.insert(1, teams.pop())
        return schedule

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.generateSchedule(3) == []
        for n in (5, 6, 7, 12):
            games = self.generateSchedule(n)
            assert len(games) == n * (n - 1)
            assert set(map(tuple, games)) == {(i, j) for i in range(n) for j in range(n) if i != j}
            assert all(set(a).isdisjoint(b) for a, b in zip(games, games[1:]))
