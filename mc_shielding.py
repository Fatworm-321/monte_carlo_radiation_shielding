import matplotlib.pyplot as plt
import numpy as np

MATERIALS = {
    "lead": 1.24,
    "concrete": 0.18,
    "water": 0.086,
    "aluminum": 0.20,
}
#input and built in attenuation coefficient in cm-1 


def get_user_inputs():
  print("Available materials:", ", ".join(MATERIALS.keys()))
  material = input("Enter material (or press Enter to type custom mu): ").strip().lower()

  custom_mu_input = input("Enter custom mu in cm^-1 (or press Enter to use material default): ").strip()
  if custom_mu_input != "":
    mu = float(custom_mu_input)
    label = material if material else "custom"
  else:
    if material not in MATERIALS:
      raise ValueError(f"Unknown material '{material}'. Choose from {list(MATERIALS.keys())} or enter custom mu.")
    mu = MATERIALS[material]
    label = material

  min_x = float(input("Enter minimum thickness x (cm), e.g. 0: "))
  max_x = float(input("Enter maximum thickness x (cm), e.g. 15: "))
  steps = int(input("Enter number of thickness steps, e.g. 25: "))

  return label, mu, min_x, max_x, steps


def simulate_shielding(label, mu, min_x, max_x, steps, n_particles=10_000, seed=42):
  rng = np.random.default_rng(seed)
  x_vals = np.linspace(min_x, max_x, steps)

  mc_transmitted = []
  mc_errors = []

  for x in x_vals:
    u = np.clip(rng.uniform(0.0, 1.0, size=n_particles), 1e-15, 1.0)
    step_lengths = -np.log(u) / mu
    p = np.mean(step_lengths > x)
    mc_transmitted.append(p)
    mc_errors.append(np.sqrt(p * (1.0 - p) / n_particles))

  mc_transmitted = np.array(mc_transmitted)
  mc_errors = np.array(mc_errors)
  mc_attenuated = 1.0 - mc_transmitted
  ana_transmitted = np.exp(-mu * x_vals)
  ana_attenuated = 1.0 - ana_transmitted
  hvl = np.log(2.0) / mu

  # Graph 1: Transmission vs. Thickness using plt
  plt.figure(figsize=(8, 4.5))
  plt.errorbar(
      x_vals,
      mc_transmitted,
      yerr=mc_errors,
      fmt="o",
      capsize=3,
      label=f"MC (N={n_particles:,})",
  )
  plt.plot(x_vals, ana_transmitted, "-", label=r"Analytical ($e^{-\mu x}$)")
  plt.axvline(hvl, color="gray", linestyle="--", label=f"HVL = {hvl:.2f} cm")
  plt.title(f"Transmission ({label}, μ = {mu:.3f} cm⁻¹)")
  plt.xlabel("Thickness x (cm)")
  plt.ylabel("Transmitted Fraction (I / I₀)")
  plt.grid(True, linestyle=":", alpha=0.6)
  plt.legend()
  plt.tight_layout()

  # Graph 2: Transmitted vs. Attenuated using plt
  plt.figure(figsize=(8, 4.5))
  plt.plot(x_vals, mc_transmitted, "o--", label="MC Transmitted")
  plt.plot(x_vals, mc_attenuated, "s--", label="MC Attenuated")
  plt.plot(x_vals, ana_attenuated, "-", label=r"Analytical Attenuated ($1 - e^{-\mu x}$)")
  plt.title(f"Attenuation Breakdown ({label}, μ = {mu:.3f} cm⁻¹)")
  plt.xlabel("Thickness x (cm)")
  plt.ylabel("Fraction")
  plt.grid(True, linestyle=":", alpha=0.6)
  plt.legend()
  plt.tight_layout()

  plt.show()


if __name__ == "__main__":
  label, mu, min_x, max_x, steps = get_user_inputs()
  simulate_shielding(label, mu, min_x, max_x, steps)