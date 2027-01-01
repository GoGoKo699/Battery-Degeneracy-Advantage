# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The script builds the two successful contractions and checks commutation with total energy, the norm bound and all four matrix units of the qubit input. Checking only diagonal inputs would also accept a dephased output. The reported finite probabilities use z=0.45 before adjustment.

## Example output

```text
simple success 0.44362761 distance 0.11899948
tagged success 0.43002336 distance 0.04439253
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/degeneracy.md) establishes the quantified result.
