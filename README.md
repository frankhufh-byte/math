# AI4Math research notes

Two working notes on integer sequences and the arithmetic of Collatz orbits.

| Note | Files | Result |
| --- | --- | --- |
| Local statistics of Mersenne Collatz orbits | [PDF](mersenne-collatz.pdf) · [LaTeX](mersenne-collatz.tex) | An exact $75\%$ prefix lower bound for strict first-step descent after the initial climb, its equality cases, and a uniform bound for finite-word counts. |
| Binary digit parity under multiplication by 3 | [PDF](binary-times-three.pdf) · [LaTeX](binary-times-three.tex) · [Note](binary-times-three.md) · [Verifier](verify_binary_three.py) | A certified sharp-constant enclosure and a digit theorem for every extremal mantissa. Ones are two or three places apart and have an explicit irrational frequency. |

The Mersenne source is a working draft. Its author line is left blank pending the choice of a public byline. Its orbit
coalescence identity has a precedent in
[Hercher, *There are no Collatz m-cycles with m ≤ 91*, Lemma 9](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html).
The draft's prefix bound concerns descent relative to the post-climb odd
landing point.
