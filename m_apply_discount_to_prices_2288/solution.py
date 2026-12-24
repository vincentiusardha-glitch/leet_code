# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2288.Apply%20Discount%20to%20Prices


class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        ans = []
        for w in sentence.split():
            if w[0] == '$' and w[1:].isdigit():
                w = f'${int(w[1:]) * (1 - discount / 100):.2f}'
            ans.append(w)
        return ' '.join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.discountPrices('there are $1 $2 and 5$ candies in the shop', 50) == 'there are $0.50 $1.00 and 5$ candies in the shop'
        assert self.discountPrices('1 2 $3 4 $5 $6 7 8$ $9 $10$', 100) == '1 2 $0.00 4 $0.00 $0.00 7 8$ $0.00 $10$'
