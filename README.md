Data Degradation Modeling in Digital Storage Systems
Project Overview
This project models data degradation in digital storage systems using systems of ordinary differential equations (ODEs). It consists of two main parts analyzing data flow and integrity in multi-processor environments.

Project Structure
three_processor_system.py - Part 1: Open system with three processors

two_processor_system.py - Part 2: Closed system with two processors

Part 1: Three-Processor Open System
Models data flow between three processors (A, B, C) in an open system with external data sources and sinks. Analyzes I/O data distribution with multiple flow paths and external network connections.

Part 2: Two-Processor Closed System
Models data exchange between two processors in a closed system with asymmetric transfer rates. Demonstrates data conservation and steady-state behavior in an isolated environment.

Installation Requirements
Python Packages
pip install numpy scipy matplotlib
Required Libraries
NumPy 1.21+

SciPy 1.7+

Matplotlib 3.5+

Usage
Running Part 1 (Three-Processor System)
python three_processor_system.py
Running Part 2 (Two-Processor System)
python two_processor_system.py
Output Features
Part 1 Outputs:
Time evolution graphs of I/O data in all three processors

Steady-state analysis and values

Eigenvalue analysis for system stability

Data flow visualization

Part 2 Outputs:
Comparative graphs (numerical vs analytical solutions)

Terminal output with comprehensive system analysis

Steady-state values and verification metrics

Data conservation validation

Mathematical Basis
Both implementations use:

Systems of first-order linear ODEs

Matrix exponential methods for analytical solutions

Numerical integration via SciPy's solve_ivp

Eigenvalue analysis for stability determination

Key Features
Dual Verification: Both numerical and analytical solutions

Comprehensive Analysis: Terminal output with system metrics

Professional Visualization: Publication-ready graphs

Modular Design: Easy to modify system parameters

Error Checking: Numerical-analytical solution verification

Model Parameters
Data units: Megabytes (MB)

Time units: Seconds

Rate constants: sec⁻¹

Initial conditions based on problem specifications

Expected Results
Stable system behavior (all eigenvalues ≤ 0)

Data conservation in closed systems

Exponential approach to steady state

Perfect match between numerical and analytical solutions

Applications
Digital storage system design

Data integrity analysis

Network resource allocation

System performance optimization

Part 2: Two-Processor Closed System
Overview
Part 2 analyzes a closed two-processor system modeling data degradation through asymmetric data exchange. The system demonstrates how data redistributes between processors with different transfer rates (2 MB/sec from A→B and 3 MB/sec from B→A), while maintaining total data conservation. This simulation provides insights into steady-state behavior and transient dynamics in isolated storage systems.

Results
The analysis reveals that the system reaches equilibrium with Processor A containing 120 MB and Processor B containing 80 MB, representing a net redistribution of 20 MB between processors. The time constant of 20 seconds characterizes the exponential approach to steady state, with data conservation verified throughout the simulation (maintaining 200 MB total). Both numerical and analytical solutions show perfect agreement, validating the mathematical model.

Key Findings
Steady State Distribution: Processor A: 120 MB, Processor B: 80 MB

Data Conservation: Total system data remains constant at 200 MB

System Stability: All eigenvalues real and non-positive (0, -0.05)

Verification: Numerical and analytical solutions show negligible error (< 10^-6)