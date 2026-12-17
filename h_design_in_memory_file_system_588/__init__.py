"""
588. Design In-Memory File System

Implement an in-memory file system supporting recursive directory creation, append, read and sorted listing. Listing a file returns its name alone.

Example 1:
Input: mkdir /a/b, ls /
Output: ["a"]

Example 2:
Input: append hi then there to /file, read /file
Output: "hithere"

Explanation:
Creating nested directories adds only the first name to root. Two appends preserve their order.

Constraints:
    At most 300 valid operations. Absolute paths of length 1 to 100 have lowercase names and no trailing slash except root. Content has 1 to 50 lowercase letters.
"""
