"""
843. Guess the Word

Find the secret six-letter word by submitting dictionary guesses to Master.guess. Each reply counts letters matching in the same position. Guess the secret within the allowed calls.

Example 1:
Input: ["abcdef","abcdeg","abcxyz"], secret abcdeg
Output: secret guessed

Example 2:
Input: ["aaaaaa"], secret aaaaaa
Output: secret guessed

Explanation:
A five-position match rules out words differing at two positions. A one-word dictionary needs one guess.

Constraints:
    1 to 100 distinct six-letter lowercase words. The judge permits 10 to 30 calls.
"""
