# Energy degeneracy doubles the battery restoration exponent

## Model

A qubit with energies zero and one and an independent battery in state β enter a device. The battery has levels 0 through L with positive finite multiplicities. The simple ladder has multiplicity one throughout. Flags and any fresh ancillary degrees of freedom have zero Hamiltonian and begin uncorrelated with the battery. All dynamics preserve total energy. On a declared success the reduced qubit map must be exactly p times the bit-flip channel, with fixed 0 < p < 1. Independent thinning can lower a greater probability to p. Include no side record correlated with the initial battery. In particular a label correlated with its preparation must count within its multiplicity.

The success map on the joint output factors into the flipped input and a battery state γ. To see this, purify the battery and all fresh ancillas, and include the successful flag and environment in a single successful contraction. The outputs on the two input basis states must have the specified flipped qubit, because its marginal is pure. The output on their superposition requires the two residual vectors to agree, including phase. This also proves correctness for an arbitrary input reference. The output battery includes any internal label but the comparison excludes its purification. Failure is unrestricted.

## Result

Minimize the conditional half trace norm δ of γ−β. Let the infima under the simple ladder restriction and arbitrary finite multiplicities be δ₁ and δ₊ respectively. For integer L growing at fixed p,

```math
\lim_{L\to\infty}\frac{-\log\delta_1}{L}
=\frac{\log(1/p)}4,\qquad
\lim_{L\to\infty}\frac{-\log\delta_+}{L}
=\frac{\log(1/p)}2 .
```

The second rate needs at most ⌊L/2⌋+1 levels of degeneracy and a total dimension at most (⌊L/2⌋+1)²+1. Neither bound charges synthesis time or initial state preparation. The rates compare energy spans. The Hilbert-space dimensions may differ.

For example, at p=1/2 the simple battery needs asymptotically four extra units of span per bit in the return accuracy, while the labeled design needs two. The statement concerns accuracy of one conditioned operation and does not promise indefinite repeated success.

## Proof route

[Where the second factor of two enters](degeneracy.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
