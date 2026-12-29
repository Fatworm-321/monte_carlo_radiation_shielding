# Monte Carlo Radiation Shielding and Attenuation Simulator

## 1. Purpose and Features
* **Purpose:** Radiation intensity decreases exponentially as it passes through a shield ($I = I_0 e^{-\mu x}$). Because real particle interactions are random, this program uses Monte Carlo sampling to simulate thousands of individual particles and show how their random free-path distances match the analytical formula.
* **Key Features:**
  * Built-in linear attenuation coefficients ($\mu$, in $\text{cm}^{-1}$) for `lead` ($1.24$), `concrete` ($0.18$), `water` ($0.086$), and `aluminum` ($0.20$).
  * Option to enter a custom $\mu$ value to override the material preset.
  * Customizable thickness sweep (`min_x`, `max_x`, `steps`).
  * Monte Carlo simulation with `n_particles=10_000` and reproducible `seed=42`, plus standard error bars and Half-Value Layer ($\text{HVL}$).
  * Two `Matplotlib` (`plt`) graphs: Transmission vs. Thickness and Attenuation Breakdown.

---

## 2. Theory and Equations
For uncollided radiation passing through a uniform slab of thickness $x$ ($\text{cm}$) with linear attenuation coefficient $\mu$ ($\text{cm}^{-1}$):

* **Exponential Attenuation Law:**
  $$I(x) = I_0 e^{-\mu x}$$
  * $I_0$: Initial uncollided radiation intensity.
  * $I(x)$: Transmitted uncollided intensity after thickness $x$.
  * $\mu$: Linear attenuation coefficient ($\text{cm}^{-1}$).
* **Analytical Fractions:**
  * Transmitted fraction: $e^{-\mu x}$
  * Attenuated fraction: $1 - e^{-\mu x}$
* **Monte Carlo Free-Path Sampling:**
  Using a uniform random number $u \in (0, 1)$, each particle's travel distance $s$ before its first interaction is:
  $$s = -\frac{\ln(u)}{\mu}$$
  * If $s > x$, the particle is **transmitted**.
  * If $s \le x$, the particle is **attenuated** from the uncollided beam.
* **Simulated Fraction, Standard Error, and Half-Value Layer:**
  * Transmitted fraction: $p = \frac{1}{N} \sum_{i=1}^{N} \mathbf{1}(s_i > x)$, where $N$ is the number of simulated particles.
  * Attenuated fraction: $1 - p$.
  * Standard error: $\text{SE} = \sqrt{\frac{p(1 - p)}{N}}$.
  * Half-Value Layer ($\text{HVL}$): $\text{HVL} = \frac{\ln(2)}{\mu}$ (the thickness where half of the uncollided beam is blocked).

---

## 3. Installation and Usage
* **Requirements:** Python 3.9+, `numpy`, `matplotlib`.
* **Install packages:**
  ```bash
  pip install numpy matplotlib
  ```
* **Run the simulator:**
  ```bash
  python mc_shielding.py
  ```
* **Example interactive inputs:**
  ```text
  Available materials: lead, concrete, water, aluminum
  Enter material name: concrete
  Enter custom mu (cm^-1) or press Enter to use default:
  Enter minimum thickness (cm): 0
  Enter maximum thickness (cm): 15
  Enter number of thickness steps: 25
  ```
## 4. Results and Output
The script generates two separate `plt` figures:
1. **Transmission (`label`, μ = ... cm⁻¹):** Plots the Monte Carlo transmitted fraction $p$ with vertical error bars ($\pm \text{SE}$), the smooth analytical curve $e^{-\mu x}$, and a vertical dashed line at $\text{HVL}$.
2. **Attenuation Breakdown (`label`, μ = ... cm⁻¹):** Plots Monte Carlo transmitted ($p$) and attenuated ($1 - p$) fractions alongside the analytical attenuated curve $1 - e^{-\mu x}$.

- Example check: for `concrete` ($\mu = 0.18\text{ cm}^{-1}$), $\text{HVL} = \ln(2)/0.18 \approx 3.85\text{ cm}$.
- Example check: for `lead` ($\mu = 1.24\text{ cm}^{-1}$), $\text{HVL} = \ln(2)/1.24 \approx 0.56\text{ cm}$.


### Execution Screenshots
<img width="1094" height="370" alt="inputs" src="https://github.com/user-attachments/assets/3f78763c-827d-491b-8be2-73f9e1c81dcc" />
<img width="1588" height="1004" alt="transmission" src="https://github.com/user-attachments/assets/6ae247e4-d0af-4750-b4ed-f98f353ee826" />
<img width="1596" height="996" alt="attenuation breakdown" src="https://github.com/user-attachments/assets/df17502f-af02-4341-a87e-789a5a46e8ee" />


---

## 5. Code Architecture
- **`MATERIALS` (dictionary):** Stores the built-in linear attenuation coefficients ($\text{cm}^{-1}$) for `"lead"`, `"concrete"`, `"water"`, and `"aluminum"`.
- **`get_user_inputs()`:** Uses `input()` to collect `material`, optional `custom_mu_input`, `min_x`, `max_x`, and `steps`. Raises a `ValueError` if no custom $\mu$ is provided and the material is not in `MATERIALS`. Returns `(label, mu, min_x, max_x, steps)`.
- **`simulate_shielding(label, mu, min_x, max_x, steps, n_particles=10_000, seed=42)`:**
  - Creates a reproducible NumPy generator (`rng = np.random.default_rng(seed)`) and thickness array (`x_vals = np.linspace(min_x, max_x, steps)`).
  - Loops over each thickness `x` in `x_vals`: draws uniform numbers `u`, clips them to `[1e-15, 1.0]` to avoid `np.log(0)`, calculates free-path step lengths `step_lengths = -np.log(u) / mu`, and computes `p = np.mean(step_lengths > x)` and standard error `np.sqrt(p * (1.0 - p) / n_particles)`.
  - Computes `mc_attenuated = 1.0 - mc_transmitted`, `ana_transmitted = np.exp(-mu * x_vals)`, `ana_attenuated = 1.0 - ana_transmitted`, and `hvl = np.log(2.0) / mu`.
  - Creates and displays both figures using `plt.figure(...)`, `plt.errorbar(...)`, `plt.plot(...)`, `plt.axvline(...)`, and `plt.show()`.
- **`if __name__ == "__main__":`:** Runs `get_user_inputs()` and passes the returned values into `simulate_shielding()`.

---

## 6. References
- Knoll, G. F. *Radiation Detection and Measurement*. Wiley.
- Landau, D. P., & Binder, K. *A Guide to Monte Carlo Simulations in Statistical Physics*. Cambridge University Press.
- NumPy documentation: https://numpy.org/doc/
- Matplotlib `pyplot` documentation: https://matplotlib.org/stable/api/pyplot_summary.html
