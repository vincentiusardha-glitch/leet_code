import sqlite3


class Solution:
    query = """
SELECT sample_id, dna_sequence, species,
       dna_sequence LIKE 'ATG%' AS has_start,
       SUBSTR(dna_sequence, -3) IN ('TAA','TAG','TGA') AS has_stop,
       dna_sequence LIKE '%ATAT%' AS has_atat,
       dna_sequence LIKE '%GGG%' AS has_ggg
FROM Samples ORDER BY sample_id
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Samples (sample_id, dna_sequence, species)")
        db.executemany("INSERT INTO Samples VALUES (?, ?, ?)", [[1, 'ATGCTAGCTAGCTAA', 'Human'], [2, 'GGGTCAATCATC', 'Human'], [3, 'ATATATCGTAGCTA', 'Human'], [4, 'ATGGGGTCATCATAA', 'Mouse'], [5, 'TCAGTCAGTCAG', 'Mouse'], [6, 'ATATCGCGCTAG', 'Zebrafish'], [7, 'CGTATGCGTCGTA', 'Zebrafish']])
        assert sorted(self.solve(db)) == [(1, 'ATGCTAGCTAGCTAA', 'Human', 1, 1, 0, 0), (2, 'GGGTCAATCATC', 'Human', 0, 0, 0, 1), (3, 'ATATATCGTAGCTA', 'Human', 0, 0, 1, 0), (4, 'ATGGGGTCATCATAA', 'Mouse', 1, 1, 0, 1), (5, 'TCAGTCAGTCAG', 'Mouse', 0, 0, 0, 0), (6, 'ATATCGCGCTAG', 'Zebrafish', 0, 1, 1, 0), (7, 'CGTATGCGTCGTA', 'Zebrafish', 0, 0, 0, 0)]
        db.close()
