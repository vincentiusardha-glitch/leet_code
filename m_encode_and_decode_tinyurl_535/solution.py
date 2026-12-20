# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0535.Encode%20and%20Decode%20TinyURL
from collections import defaultdict


class Codec:
    def __init__(self):
        self.m = defaultdict()
        self.idx = 0
        self.domain = 'https://tinyurl.com/'

    def encode(self, longUrl: str) -> str:
        """Encodes a URL to a shortened URL."""
        self.idx += 1
        self.m[str(self.idx)] = longUrl
        return f'{self.domain}{self.idx}'

    def decode(self, shortUrl: str) -> str:
        """Decodes a shortened URL to its original URL."""
        idx = shortUrl.split('/')[-1]
        return self.m[idx]


class Solution:

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(L)

        codec = Codec()
        url = "https://leetcode.com/problems/encode-and-decode-tinyurl/"
        assert codec.decode(codec.encode(url)) == url
