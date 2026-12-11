import numpy as np
from scipy.stats import norm

L = 8.0
D = 1.4e6
Delta = 6e-3

m0 = 0.75 * L
x0 = m0
sigma = np.sqrt(2 * D * Delta)

expected_displacement = 0.0
probability_sum = 0.0

N = 1000

for n in range(-N, N+1):
    left_boundary = n * L
    right_boundary = (n + 1) * L

    p_n = (
        norm.cdf(right_boundary, loc=m0, scale=sigma)
        - norm.cdf(left_boundary, loc=m0, scale=sigma)
    )

    m_n = (n + 0.75) * L

#    print(f"m_{n}: {m_n} | p_{n}: {p_n} | m_{n}*p_{n}: {p_n * m_n}")

    expected_displacement += p_n * (m_n - x0)
    probability_sum += p_n

print(f"Erwartete Distanz: {expected_displacement:.6f} nm")
print(f"Wahrscheinlichkeitssumme: {probability_sum:.12f}")
