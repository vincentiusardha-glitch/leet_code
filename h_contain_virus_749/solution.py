class Solution:
    def containVirus(self, isInfected: list[list[int]]) -> int:
        active = set()
        healthy = set()
        for i, row in enumerate(isInfected):
            for j, v in enumerate(row):
                (active if v else healthy).add((i, j))
        walls = 0
        while active:
            regions = []
            unseen = active.copy()
            while unseen:
                stack = [unseen.pop()]
                cells = set()
                frontier = set()
                edges = 0
                while stack:
                    x, y = stack.pop()
                    cells.add((x, y))
                    for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if p in healthy:
                            frontier.add(p)
                            edges += 1
                        elif p in unseen:
                            unseen.remove(p)
                            stack.append(p)
                regions.append((cells, frontier, edges))
            worst = max(regions, key=lambda r: len(r[1]))
            if not worst[1]:
                break
            walls += worst[2]
            active -= worst[0]
            for region in regions:
                if region is not worst:
                    active.update(region[1])
                    healthy.difference_update(region[1])
        return walls

    def run(self):
        # Time Complexity: O(V^2 for V cells)
        # Space Complexity: O(V)

        assert self.containVirus([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 4
        assert self.containVirus([[1, 1]]) == 0
        assert (
            self.containVirus(
                [
                    [0, 1, 0, 0, 0, 0, 0, 1],
                    [0, 1, 0, 0, 0, 0, 0, 1],
                    [0, 0, 0, 0, 0, 0, 0, 1],
                    [0, 0, 0, 0, 0, 0, 0, 0],
                ]
            )
            == 10
        )
