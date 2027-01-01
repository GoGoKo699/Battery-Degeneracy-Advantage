# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Use §§2.1.3 and 2.2.2 for purification and the isometric realization of a successful branch. Section 3.1.1 gives the operational meaning of half trace distance. Translate the environment vectors of a purification into the rᵢ in the proof. Conservation makes those vectors visible through the collinearity argument, an additional constraint specific to this gate.

The first 11 steps connect the physical inputs with the mathematical question. The remaining 19 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What must the device flip? | Preserve a superposition as well as its populations. | [Model](../science/README.md) |
| M02 | Where can energy go? | Follow each sign of the single-gap transfer. | [Model](../science/README.md) |
| M03 | Which label counts as battery space? | Distinguish fresh flags from correlated labels. | [Model](../science/README.md) |
| M04 | How do we represent a mixed supply? | Expand a purification in energy vectors. | [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M05 | What is a successful branch? | Write a contraction with a success record. | [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M06 | How can failure be included? | Complete a contraction without changing the energy. | [Two filters](../science/degeneracy.md) |
| M07 | Why is the residual common? | Use a superposition to align the two residual vectors. | [Model](../science/README.md) |
| M08 | How is disturbance read? | Apply half trace distance to the battery alone. | [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M09 | How can the battery keep hidden coherences? | Read matrix entries from Gram inner products. | [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M10 | What budget is fixed? | Compare multiplicity at fixed highest energy. | [Model](../science/README.md) |
| M11 | Which asymptotic question remains? | Hold success probability fixed while growing the ladder. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M12 | Why are both neighbors required? | Use the exact flip in opposite directions. | [Populations](../science/degeneracy.md) |
| M13 | What happens at a boundary? | Identify levels that cannot receive successful mass. | [Populations](../science/degeneracy.md) |
| M14 | Why start at a peak? | Find a nonexponentially small initial population. | [Populations](../science/degeneracy.md) |
| M15 | How many steps are needed? | Use the nearer endpoint to limit decay length. | [Populations](../science/degeneracy.md) |
| M16 | What rate do populations permit? | Sum the one-step lower bounds to the endpoint. | [Populations](../science/degeneracy.md) |
| M17 | What does a simple spectrum add? | Factor the successful vector through a single input level. | [Coherence](../science/degeneracy.md) |
| M18 | Why does distance two matter? | Identify the two input levels feeding one destination. | [Coherence](../science/degeneracy.md) |
| M19 | How is an entire chain constrained? | Use collinearity separately on each parity. | [Coherence](../science/degeneracy.md) |
| M20 | Where may the chain end? | Stop at the first zero in returned mass. | [Coherence](../science/degeneracy.md) |
| M21 | Which anchor has enough weight? | Use success to lower-bound the second parity. | [Coherence](../science/degeneracy.md) |
| M22 | How does a coherence constrain population change? | Use positivity on the returned two-level minor. | [Coherence](../science/degeneracy.md) |
| M23 | Why does the exponent halve? | Iterate square roots instead of probabilities. | [Coherence](../science/degeneracy.md) |
| M24 | How can a packet meet the inequalities? | Choose a two-sided geometric population law. | [Simple packet](../science/degeneracy.md) |
| M25 | What does deleting an endpoint cost? | Convert lost pure-state weight to trace distance. | [Simple packet](../science/degeneracy.md) |
| M26 | How can a neutral label help? | Store coherent packets of several widths. | [Labeled mixture](../science/degeneracy.md) |
| M27 | Which transition preserves a packet? | Shift the energy and shrink its allowed interval. | [Labeled mixture](../science/degeneracy.md) |
| M28 | Why choose geometric weights times widths? | Cancel the conditional success factor. | [Labeled mixture](../science/degeneracy.md) |
| M29 | How is the requested probability met? | Add slight slack then thin independently. | [Two filters](../science/degeneracy.md) |
| M30 | What does the faster rate purchase? | Compare disturbance and total dimensions under the same span. | [Model](../science/README.md) |
