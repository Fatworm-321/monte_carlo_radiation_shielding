# AI Usage Declaration (`AI_USAGE.md`)

## 1. AI Tool Used and Purpose
* **Tool:** Gemini (Google)
* **Purpose:** Brainstorming a useful and realistic project idea around nuclear attenuation, explaining Monte Carlo simulation concepts in plain language, writing customizable input code (`get_user_inputs()`), structuring the `plt` plotting code, and drafting repository documentation (`README.md`, `DEVELOPMENT.md`, `AI_USAGE.md`).

---

## 2. Honest Breakdown of AI Assistance

### A. Coming Up with the Project Idea
* I already knew I wanted to do a project related to nuclear attenuation, inspired by a university class I took during high school at **KU Leuven** in Belgium.
* However, I was unsure what kind of project would be genuinely useful and realistic within my own programming capability. I asked AI for help turning that general interest into a concrete, achievable project scope.

### B. Learning Concepts Like Monte Carlo Simulation
* While I already understood exponential attenuation ($I = I_0 e^{-\mu x}$), I had not heard of Monte Carlo simulation before this project.
* I used AI to explain how random free-path sampling ($s = -\ln(u)/\mu$) works and how simulating many individual particles connects to exponential attenuation and the attenuated vs. transmitted fractions.

### C. Writing Customizable Input Code (`get_user_inputs()`)
* I wrote `def get_user_inputs()` completely with AI because I did not know how to write customizable code that takes user inputs for materials, optional custom $\mu$ values, and thickness ranges (`min_x`, `max_x`, `steps`) and connects them to the simulation.
* I also asked AI to help structure `simulate_shielding()` and the two `plt` figures without using `ax` subplots.

### D. Repository Documentation (`README.md`, `DEVELOPMENT.md`, and `AI_USAGE.md`)
* I used AI to help draft and organize `README.md`, `DEVELOPMENT.md`, and `AI_USAGE.md` so they match my exact `mc_shielding.py` script and the course rubric requirements.

---

## 3. What I Reviewed and Tested Myself
* I ran `mc_shielding.py` myself, entered different materials, custom $\mu$ values, and thickness ranges, and checked the resulting `plt` graphs against exponential attenuation ($e^{-\mu x}$) and Half-Value Layer ($\text{HVL} = \ln(2)/\mu$).
* I reviewed and edited the documentation so it accurately reflects what I built, what I understood, and where I needed help.

---

## 4. Key Conversation Records
1. **Me:** explain this entire porject to me so i understand what im actually doing but not in a python sense, i get exponential attenuation but i have not heard of monte carlo simulation


   **AI:** At its core, this project is about watching a **macroscopic physics law emerge from individual random events**.

   Since you already understand **exponential attenuation** ($I = I_0 e^{-\mu x}$), you already know the big-picture answer: as you make a shield thicker ($x$) or use a material with a higher attenuation coefficient ($\mu$), the fraction of uncollided radiation making it through drops exponentially.

   What **Monte Carlo simulation** adds is the *microscopic story* behind that formula.

   ### 1. What Is a Monte Carlo Simulation?
   Named after the famous Monte Carlo casino, a **Monte Carlo simulation** is a method that uses **randomness and probability** to imitate a physical system when exact formulas get complicated or when events happen by chance.

   Instead of solving a single equation for the whole beam at once, you:
   1. Pick a rule for how a single random event behaves (for example, how far a particle is likely to travel before hitting an atom).
   2. Use random numbers to play out **one single particle's journey** from start to finish.
   3. Repeat that process **thousands or millions of times**.
   4. Count the results and take averages to see the overall pattern.

   Think of flipping a fair coin: one flip is unpredictable, but flip it 10,000 times and about 50% come up heads. A Monte Carlo simulation does the same thing for physics—except the "coin flips" follow physics probabilities instead of 50/50 odds.

   ### 2. How Exponential Attenuation and Monte Carlo Connect
   In real matter, atoms are spread out, so a photon or neutron does not march in a neat, predictable ruler-straight line before hitting something. Each particle has a **mean free path** ($\lambda_{\text{mfp}} = 1/\mu$), which is the *average* distance it travels between interactions:
   * Some particles happen to slip straight through a thick slab without hitting anything.
   * Some interact almost immediately near the front surface.
   * Because the probability of interacting per unit distance stays constant in a uniform material, the distance a single particle travels before its next interaction follows an **exponential probability distribution**.

   When you simulate lots of particles using that random step rule and check how many reach depth $x$ without interacting, the fraction that survives naturally follows **$e^{-\mu x}$**.

   ### 3. What Your Entire Project Is Actually Doing
   Conceptually, your project has four main ideas working together:
   1. **Setting Up the Shield & Beam:** You define a shield (like lead, concrete, water, or aluminum) with a chosen thickness and attenuation strength ($\mu$), along with how many particles you want to test.
   2. **Simulating Individual Particle Histories:** Each particle enters the shield and "rolls the dice" to pick a random distance until its next interaction. If that interaction happens *beyond* the shield's thickness, the particle **transmits** (gets through). If it happens *inside* the shield, the particle is **attenuated** (absorbed or removed from the uncollided beam—or scattered, if you include scattering).
   3. **Comparing Randomness to the Formula:** After running all particles, you check what fraction made it through. Because it uses random sampling, running 200 particles gives a noisy, bumpy estimate, while running 100,000 particles settles closely onto the smooth $e^{-\mu x}$ curve. You can also check benchmarks like the **half-value layer** (the thickness where roughly half the beam is stopped).
   4. **Exploring "What-If" Scenarios:** Once the model runs, you can test questions like: *How much thicker does concrete need to be than lead to give similar shielding? How much does statistical noise shrink if I test 10 times as many particles?*

3. **Me:** I need your help with the ten minute video, how should i direct it


   **Gemini:** With the December 31 deadline coming up in a few days, the easiest way to direct a solid 10-minute video is to **record your screen and talk through your actual project in order**—no fancy editing, no memorized script, just walking a classmate or grader through what you built.

   Think of the video as 5 short chapters:

   ### 10-Minute Video Structure
   * **0:00 – 1:00 | Intro & Why You Picked It**
     * *Show:* Your GitHub repo front page (`README.md` title).
     * *Say:* What the project is (Monte Carlo Radiation Shielding and Attenuation Simulator), what inspired it (your KU Leuven course interest in nuclear attenuation), and the big idea—comparing random particle distances against the formula $I = I_0 e^{-\mu x}$.
   * **1:00 – 2:30 | Quick Physics Concept**
     * *Show:* Section 2 of `README.md` (the equations).
     * *Say:* Keep it simple:
       * $x$ is thickness, $\mu$ is how strongly the material stops radiation.
       * Each particle travels a random distance $s = -\ln(u)/\mu$.
       * If $s > x$, it passes through (transmitted); otherwise it's stopped (attenuated).
       * Mention what $\text{HVL}$ (Half-Value Layer) means—the thickness that blocks half the beam.
   * **2:30 – 5:00 | Code Walkthrough (`mc_shielding.py`)**
     * *Show:* Scroll through `mc_shielding.py` in your editor.
     * *Point out just 3 things:*
       1. `MATERIALS` dictionary (the 4 built-in presets in $\text{cm}^{-1}$).
       2. `get_user_inputs()` (asks for material, optional custom $\mu$, `min_x`, `max_x`, `steps`).
       3. `simulate_shielding()` (clips `u` so `log(0)` never crashes, calculates `step_lengths`, computes fraction `p`, standard error, and `hvl`, then draws the two `plt` graphs).
   * **5:00 – 7:30 | Live Demo Run**
     * *Show:* Your terminal and the two `Matplotlib` windows.
     * *Do:* Run `python mc_shielding.py` live once—for example, `concrete`, `min_x = 0`, `max_x = 15`, `steps = 25`.
     * *Explain the graphs:*
       * **Graph 1 (Transmission):** Point out how the Monte Carlo dots with error bars line up with the smooth $e^{-\mu x}$ curve, and point to the dashed `HVL` line (around $3.85\text{ cm}$ for concrete).
       * **Graph 2 (Attenuation Breakdown):** Show how transmitted goes down while attenuated goes up to match $1 - e^{-\mu x}$.
     * *(Optional bonus if you have extra time)*: Do a quick second run with `lead` (`0` to `5` cm) to show how much faster a high-$\mu$ material blocks radiation.
   * **7:30 – 9:30 | Development Log & Honest AI Usage**
     * *Show:* `DEVELOPMENT.md` and `AI_USAGE.md`.
     * *Say:* Mention what you changed or kept simple (two separate `plt` windows instead of subplots, handling `log(0)`), and briefly explain honestly how you used AI (brainstorming the scope, learning Monte Carlo sampling, building `get_user_inputs()`, and organizing the `.md` docs) plus how you tested the script yourself.
   * **9:30 – 10:00 | Quick Wrap-Up**
     * *Show:* Your GitHub repo folder view showing all files (`mc_shielding.py`, `README.md`, `DEVELOPMENT.md`, `AI_USAGE.md`).
     * *Say:* One sentence wrapping up what you learned and thanking the reviewer.

   ### Quick Recording Tips
   * **Zoom in slightly** on your code editor and terminal (`Ctrl` + `+` / `Cmd` + `+`) so text is easy to read in the recording.
   * **Have your terminal ready** in the right folder before hitting record so you don't waste time navigating.
   * **Don't stress over small stumbles**—pausing for a second and correcting yourself is totally normal for a 10-minute walkthrough.
```[cite: 1]
