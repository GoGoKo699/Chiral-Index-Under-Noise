# A noisy shift without visible flags

**With independent replacement by I/2 at rate 3/4, depth at fixed half-diamond error in (0,1) is asymptotic to ln(n)/ln(7).**

For a right shift on a full qubit ring the reduced transfer has rank one in the usual overlap geometry. Each single-site depolarizer has Pauli multipliers (1, 1/4, 1/4, 1/4), so the exact target retains that rank. A simulator with no extra sites can condition its nearest-neighbor unitary layers on the future mask, which the observer never sees. Use the signed correlations XX, −YY, ZZ between an output and the predecessor reference. Their single-pair pass probability including the identity term is (1+3/4)/4. For d+1 sites a depth-d moving cut forces at least half the clean mass to be missing. Repeated separated tests detect the deficit on the scale set by (1/4)²/(7/16) = 1/7 per site. In the opposite direction a controller can split long runs by random local Pauli gates. The second moment of the modified Pauli probabilities has the same base 1/7. The argument depends on the particular known target and hidden independent masks. It gives no universal depth estimate from rank.

## How to check the transfer

Contract the three signed Pauli correlations with a Bell projector. Derive 7/16 and compare rank recovery with detecting a small deficit in many window tests.

The noisy Pauli transfer identifies a Bell statistic for the averaged channel and separates exact index recovery from simulation cost. The moving cut bounds transfer through a clean interval and a reverse SWAP sequence implements short runs. The [full proof in Quantum-Shift-Erasure-Depth](https://github.com/GoGoKo699/Quantum-Shift-Erasure-Depth/blob/main/science/hidden-replacements.md) gives the joint argument.

[Learning guide](../learning/README.md) · [Overview](../README.md)
