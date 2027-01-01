# Where the second factor of two enters

## A limit from the energy populations

Call the input and returned energy probabilities bᵢ and gᵢ, extended by zero outside the ladder. Exact operation on each basis input and energy conservation imply

```math
p g_i\le b_{i-1},\qquad p g_i\le b_{i+1}.
```

Indeed the two possible inputs shift the battery in opposite directions, so every output level needs a source on both sides. In particular g₀ and g_L vanish. Also the absolute population difference at any level is at most δ by the variational form of trace distance.

Choose a peak bₖ≥1/(L+1) and walk toward the nearest end, writing s=0,1,… for distance along that walk and d≤L/2 for its length. In the following inequalities use subscripts in this walk coordinate. Iterating gives

```math
b_s\ge p^s b_0-\frac{p\delta}{1-p}.
```

At the end b_d≤δ, hence δ≥(1−p)pᵈ/(L+1). This proves the universal restriction on the rate. A simple ladder obeys a stronger one.

## Coherence forced by a simple spectrum

Purify β as a sum of energy vectors tensored with vectors rᵢ in an inaccessible reference. Their squared norms are bᵢ and their Gram entries give the coherences of β up to conjugation. For each output level i with gᵢ positive the common successful residual vector at that level can be written in two ways. One input provides a device vector tensored with rᵢ₋₁, the other provides a device vector tensored with rᵢ₊₁. Each expression is a single tensor because the input energy eigenspace is one-dimensional. These two nonzero tensors coincide by the factorization argument. The two reference vectors are therefore collinear. The argument still holds if the successful device discards zero-energy systems.

Take the same walk from the peak. Let r be the first walk index with gᵣ zero. It exists by the boundary restriction. The case r=0 gives δ≥b₀ immediately. Otherwise suppose δ is less than b₀/2, since a larger error already suffices for the rate. Then b₁≥p b₀/2. For every s≤r, use the anchor a=0 for even s or a=1 for odd s. All intermediate g values being positive forces

```math
|\beta_{as}|=\sqrt{b_a b_s}.
```

This is just repeated collinearity along the chosen parity, including the last level even if its returned population vanishes. A matrix entry difference has magnitude at most δ because a traceless Hermitian difference has operator norm bounded by its positive trace. Positivity of γ thus gives

```math
\sqrt{b_a b_s}\le\sqrt{(b_a+\delta)g_s}+\delta .
```

Divide by √bₐ and use √(1+x)≤1+x/2 and gₛ≤1. Since both anchors have population at least p/(2(L+1)), a constant C depending only on p satisfies

```math
\sqrt{g_s}\ge\sqrt{b_s}-C(L+1)\delta .
```

Starting with the peak, combine this with √bₛ₊₁≥√p √gₛ up to the first zero. Summing the geometric series yields

```math
0=\sqrt{g_r}\ge p^{r/2}\sqrt{b_0}
-\frac{C(L+1)\delta}{1-\sqrt p}.
```

Consequently δ is bounded below by a positive p-dependent constant times p^(L/4)/(L+1)^(3/2). This strengthens the population bound even for mixed preparations. The argument fails in a degenerate energy subspace because a device can correlate an internal label with the purifying system.

## Two explicit filters

Use the subladder 0 through 2K with K=⌊L/2⌋. Let z=p+1/K for sufficiently large K, so z<1 and z^K differs from p^K by a bounded factor at fixed p. All success maps below are energy-preserving contractions. A neutral flag completes each contraction A by the complementary operator √(I−A†A) on failure, giving an isometry extendible sector by sector to a unitary.

### Simple coherent packet

Take positive amplitudes whose probabilities bᵢ are proportional to z raised to the distance from K. Remove the two endpoints and renormalize to obtain the desired returned packet with probabilities gᵢ. Write e for the deleted probability. At success probability s=z(1−e) both inequalities s gᵢ≤bᵢ₋₁,bᵢ₊₁ hold because adjacent probabilities differ by a factor z or its reciprocal.

Flip the input bit x and shift its battery level j to i=j+2x−1, multiplying that basis amplitude by √(s gᵢ/bⱼ), with zero outside the allowed range. Distinct basis inputs have distinct successful destinations. The operator is a contraction and both qubit inputs produce the same returned packet. The pure-state trace distance is √e, of order p^(K/2). For large K the success exceeds p and can be thinned.

### Labeled mixture

Use a separate neutral label k for each integer from zero through K. Within that label occupy the uniform coherent packet over levels K−k through K+k. Give this packet probability

```math
w_k=\frac{(2k+1)z^k}{\sum_{\ell=0}^K(2\ell+1)z^\ell}.
```

On input k≥1 perform the same bit flip and level shift, decrease k by one, and keep only destinations inside the new interval. All retained basis amplitudes have multiplier one. The zero packet always fails. The map is a partial permutation, conserving energy and carrying both bit values to the identical next packet on success. Each label k has success (2k−1)/(2k+1), so its outgoing mass is exactly z times the initial mass of label k−1.

The overall success is z(1−w_K), again exceeding p eventually. On success the output equals the initial mixture conditioned on label below K. The packets are orthogonal because the labels are internal, so the trace distance is exactly w_K, of order Kp^K. This attains the faster rate without hiding a preparation record outside the battery. The odd unused endpoint can have multiplicity one.

The same constructions at z=p have slightly lower success for a finite ladder. The verification script uses that convention so both the actual probability and the finite return distance can be checked without asymptotics.

[Model and theorem](README.md) · [Verification](../verification/README.md)
