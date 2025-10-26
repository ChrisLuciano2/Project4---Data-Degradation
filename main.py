import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Define the system of ODEs
def two_processor_system(t, x):
    k_AB = 0.02  # A->B rate constant
    k_BA = 0.03  # B->A rate constant
    dx1dt = k_BA * x[1] - k_AB * x[0]
    dx2dt = k_AB * x[0] - k_BA * x[1]
    return [dx1dt, dx2dt]

# Initial conditions
x0 = [100, 100]  # MB
t_span = (0, 200)  # seconds
t_eval = np.linspace(0, 200, 1000)

# Solve ODE numerically
solution = solve_ivp(two_processor_system, t_span, x0, t_eval=t_eval, method='RK45')

# Analytical solution
t = t_eval
x1_analytical = 120 - 20 * np.exp(-0.05 * t)
x2_analytical = 80 + 20 * np.exp(-0.05 * t)

# Terminal output

print("TWO-PROCESSOR DATA DEGRADATION ANALYSIS")
print(f"Initial conditions:")
print(f"  Processor A (x₁): {x0[0]} MB")
print(f"  Processor B (x₂): {x0[1]} MB")
print(f"Total system data: {x0[0] + x0[1]} MB")

print(f"\nFlow rates:")
print(f"  A → B: 2 MB/sec (k_AB = 0.02 sec⁻¹)")
print(f"  B → A: 3 MB/sec (k_BA = 0.03 sec⁻¹)")

print(f"\nSteady-state analysis:")
print(f"  Processor A: {solution.y[0][-1]:.2f} MB")
print(f"  Processor B: {solution.y[1][-1]:.2f} MB")
print(f"  Total data conserved: {solution.y[0][-1] + solution.y[1][-1]:.2f} MB")

print(f"\nSystem characteristics:")
print(f"  Time constant (τ): {1/0.05:.1f} seconds")
print(f"  Dominant eigenvalue: -0.05 sec⁻¹")
print(f"  Settling time (5τ): {5/0.05:.1f} seconds")

print(f"\nData redistribution:")
print(f"  Processor A net gain: {solution.y[0][-1] - x0[0]:.1f} MB")
print(f"  Processor B net loss: {x0[1] - solution.y[1][-1]:.1f} MB")

print(f"\nVerification:")
print(f"  Numerical-analytical error (A): {np.max(np.abs(solution.y[0] - x1_analytical)):.6f}")
print(f"  Numerical-analytical error (B): {np.max(np.abs(solution.y[1] - x2_analytical)):.6f}")
print("="*50)

# Create visualization
plt.figure(figsize=(12, 8))

# Plot numerical solution
plt.subplot(2, 1, 1)
plt.plot(solution.t, solution.y[0], 'b-', linewidth=2, label='Processor A (x₁) - Numerical')
plt.plot(solution.t, solution.y[1], 'r-', linewidth=2, label='Processor B (x₂) - Numerical')
plt.xlabel('Time (seconds)')
plt.ylabel('I/O Data (MB)')
plt.title('Two-Processor Closed System: Data Exchange Over Time')
plt.legend()
plt.grid(True, alpha=0.3)

# Add steady-state lines
plt.axhline(y=120, color='blue', linestyle='--', alpha=0.5, label='Steady State A (120 MB)')
plt.axhline(y=80, color='red', linestyle='--', alpha=0.5, label='Steady State B (80 MB)')

# Plot analytical solution
plt.subplot(2, 1, 2)
plt.plot(t, x1_analytical, 'b--', linewidth=2, label='Processor A (x₁) - Analytical')
plt.plot(t, x2_analytical, 'r--', linewidth=2, label='Processor B (x₂) - Analytical')
plt.xlabel('Time (seconds)')
plt.ylabel('I/O Data (MB)')
plt.title('Analytical Solution Verification')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()