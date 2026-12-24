# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2512.Reward%20Top%20K%20Students


class Solution:
    def topStudents(
        self,
        positive_feedback: list[str],
        negative_feedback: list[str],
        report: list[str],
        student_id: list[int],
        k: int,
    ) -> list[int]:
        ps = set(positive_feedback)
        ns = set(negative_feedback)
        arr = []
        for sid, r in zip(student_id, report):
            t = 0
            for w in r.split():
                if w in ps:
                    t += 3
                elif w in ns:
                    t -= 1
            arr.append((t, sid))
        arr.sort(key=lambda x: (-x[0], x[1]))
        return [v[1] for v in arr[:k]]

    def run(self):
        # Time Complexity: O(nlog(n)+(|ps|+|ns|+n)|s|)
        # Space Complexity: O((|ps|+|ns|)|s|+n)

        assert self.topStudents(['smart', 'brilliant', 'studious'], ['not'], ['this student is studious', 'the student is smart'], [1, 2], 2) == [1, 2]
        assert self.topStudents(['smart', 'brilliant', 'studious'], ['not'], ['this student is not studious', 'the student is smart'], [1, 2], 2) == [2, 1]
