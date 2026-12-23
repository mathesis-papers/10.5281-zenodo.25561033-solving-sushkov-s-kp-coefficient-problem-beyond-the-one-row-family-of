Solving Sushkov's KP coefficient problem beyond the one-row family of Chmutov, Kazarian and Lando
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex
or run pdflatex note.tex twice. The bibliography is part of note.tex.

Optional finite calculations use Python 3 with SymPy 1.14.0.
Run python3 check.py with assertions enabled.
The program compares the content multisets of the 33 determinant terms
for all 19 nonempty shapes inside a 3 by 3 square. In the 2 by 2 square
A, B, C, D, F are the Schur coefficients for (1), (2), (1,1), (2,1),
(2,2), respectively. With u = 1/z, the complete functions come from
the logarithmic derivative of exp(sum t_j x^j). Jacobi-Trudi gives
the five Schur polynomials. The exact residue factors as
(A*D-B*C-F) times a nonzero polynomial in the two sets of times.
The program then checks equation (5) by averaging over permutations
of up to four letters and substituting the weighted coefficients.
It prints the counts, the factored residue and a confirmation for (5).

The proof for arbitrary shapes is in the note. The linked Lean
declaration result covers the normalized affine example in all weights.
