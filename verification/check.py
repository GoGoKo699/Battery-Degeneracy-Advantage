"""Compare successful Choi vectors to the promised factorized channel."""
import numpy as np


def test(tagged):
    p, K = .45, 5
    L = 2*K
    labels = ([(i, k) for k in range(K+1) for i in range(K-k, K+k+1)]
              if tagged else [(i, 0) for i in range(L+1)])
    d = len(labels)
    levels = np.array([i for i, k in labels])
    if tagged:
        w = np.array([(2*k+1)*p**k for k in range(K+1)])
        w /= w.sum()
        P = np.array([[float(b == k)/np.sqrt(2*k+1) for a, b in labels] for k in range(K+1)])
        rho = P.T @ np.diag(w) @ P
        returned = P[:-1].T @ np.diag(w[:-1]/(1-w[-1])) @ P[:-1]
        prob, delta = p*(1-w[-1]), w[-1]
    else:
        r = p**(abs(levels-K)/2)
        r /= np.linalg.norm(r)
        q = r.copy()
        q[[0, -1]] = 0
        prob = p*(q@q)
        q /= np.linalg.norm(q)
        rho, returned = np.outer(r, r), np.outer(q, q)
        delta = np.sqrt(1-(r@q)**2)
    A = np.zeros((2*d, 2*d))
    for j, (i, k) in enumerate(labels):
        for x in range(2):
            dest = (i+2*x-1, k-int(tagged))
            if dest in labels:
                h = labels.index(dest)
                A[(1-x)*d+h, x*d+j] = 1 if tagged else np.sqrt(prob)*q[h]/r[j]
    assert np.linalg.norm(A, 2) <= 1+1e-12
    E = np.r_[levels, 1+levels]
    assert np.allclose(A*E, E[:, None]*A)
    for x in range(2):
        for y in range(2):
            xy = np.eye(2)[[x]].T @ np.eye(2)[[y]]
            out = A @ np.kron(xy, rho) @ A.T
            assert np.allclose(out, prob*np.kron(xy[::-1, ::-1], returned))
    err = sum(abs(np.linalg.eigvalsh(rho-returned)))/2
    assert abs(err-delta) < 1e-12
    # Populations alone miss the untagged disturbance.
    if not tagged:
        assert err > sum(abs((rho-returned).diagonal()))/2
    print("tagged" if tagged else "simple", f"success {prob:.8f} distance {err:.8f}")


test(False)
test(True)
