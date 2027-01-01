# Can two batteries with the same energy range differ exponentially in how well they return after an exact gate?

Take five levels numbered zero through four and center the battery at energy two. One possible labeled battery uses three packets. The first occupies level two, the second spans one through three and the last spans all five. Within each packet the amplitudes are equal. A neutral label tells the processor which interval it may use.

## Follow one successful flip

If the qubit starts in zero, it must gain energy and the battery steps down. If it starts in one, the battery steps up. Keep only the part that reaches the next narrower packet. From the five-level packet either direction lands in the same three-level packet with probability 3/5. From the three-level packet the corresponding probability is 1/3. This equality of output vectors, including their phases, protects qubit superpositions.

## A nearly stationary mixture

Take z=1/2. Unnormalized packet weights are 1, 3/2 and 5/4. Successful outgoing weights are 1/2 and 3/4. They have the initial proportions among the first two labels. Success is 1/3 and the missing final weight also has probability 1/3. The return distance equals that missing probability. This short example illustrates the recursion before any thinning.

On a simple ladder one might try to reproduce the same populations. That misses the coherences. For example, in a pure state with endpoint mass e, removing the endpoints costs √e in trace distance. The proof shows why allowing arbitrary mixed states on a simple ladder cannot recover the faster exponential rate.

[Return to the map](README.md) · [Read the proof](../science/degeneracy.md)
