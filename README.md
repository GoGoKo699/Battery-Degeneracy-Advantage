# Energy degeneracy doubles the battery restoration exponent

**Can two batteries with the same energy range differ exponentially in how well they return after an exact gate?**

Yes. A label stored within an energy level lets a mixture of coherent packets reproduce almost all its initial weight after a successful bit flip. Without that label an exact flip forces coherence across chains of occupied levels.

**For a heralded exact qubit flip at fixed success p, allowing degenerate battery levels doubles the optimal exponential rate of conditional trace-distance restoration from −log(p)/4 to −log(p)/2 per unit span.**

Compare ladders from 0 through L in units of the qubit gap. Both allow arbitrary mixed input batteries. The gate must be exact on every successful trial, including for entangled inputs. Failure can consume the battery. The score compares the returned battery itself with its input state, with no test of a purification.

## Read and reproduce

- [Model and result](science/README.md) · [Where the second factor of two enters](science/degeneracy.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
