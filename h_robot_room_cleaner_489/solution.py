class Robot:
    """Local simulator for the judge interface."""

    def __init__(self, room: list[list[int]], start: tuple[int, int] = (0, 0)):
        self.room = room
        self.position = start
        self.facing = 0
        self.cleaned = set()

    def move(self) -> bool:
        dx, dy = ((-1, 0), (0, 1), (1, 0), (0, -1))[self.facing]
        x, y = self.position
        x += dx
        y += dy
        if 0 <= x < len(self.room) and 0 <= y < len(self.room[0]) and self.room[x][y]:
            self.position = (x, y)
            return True
        return False

    def turnRight(self) -> None:
        self.facing = (self.facing + 1) % 4

    def turnLeft(self) -> None:
        self.facing = (self.facing - 1) % 4

    def clean(self) -> None:
        self.cleaned.add(self.position)


class Solution:
    def cleanRoom(self, robot: Robot) -> None:
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        visited = {(0, 0)}
        robot.clean()
        # Frames hold position, entry orientation and directions tried.
        stack = [(0, 0, 0, 0)]
        while stack:
            x, y, entry, tried = stack.pop()
            if tried == 4:
                if stack:
                    robot.turnRight()
                    robot.turnRight()
                    robot.move()
                    robot.turnRight()
                    robot.turnRight()
                    robot.turnRight()
                continue
            direction = (entry + tried) % 4
            dx, dy = directions[direction]
            dest = (x + dx, y + dy)
            stack.append((x, y, entry, tried + 1))
            if dest not in visited and robot.move():
                visited.add(dest)
                robot.clean()
                stack.append((*dest, direction, 0))
            else:
                robot.turnRight()

    def run(self):
        # Time Complexity: O(V) for V reachable cells
        # Space Complexity: O(V)
        for room, start in [
            ([[1, 0], [1, 1]], (0, 0)),
            ([[1]], (0, 0)),
            ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], (2, 1)),
        ]:
            robot = Robot(room, start)
            self.cleanRoom(robot)
            assert robot.cleaned == {
                (i, j) for i, row in enumerate(room) for j, c in enumerate(row) if c
            }
            assert robot.position == start and robot.facing == 0
        assert len(robot.cleaned) == 8
