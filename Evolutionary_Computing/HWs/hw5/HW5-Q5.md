
### **Problem Summary**

A factory produces three types of car parts and wants to determine the optimal number of each part to manufacture per week to **minimize total production costs**. This decision is subject to several constraints, including limited raw materials, machine hours, labor hours, and minimum market demand for each part.

---

### **1. Decision Variables**

These are the quantities we need to find. In the context of an evolutionary algorithm (EA), a single "individual" or "chromosome" in the population would be a potential solution represented by these variables.

*   Let `x_A` = Number of units of **Part A (Body)** to produce per week.
*   Let `x_B` = Number of units of **Part B (Engine)** to produce per week.
*   Let `x_C` = Number of units of **Part C (Brake System)** to produce per week.

These variables must be non-negative integers (`x_A, x_B, x_C >= 0`).

---

### **2. Objective Function (To Be Minimized)**

The goal is to minimize the total weekly cost. The total cost is the sum of raw material costs, labor costs, and machine costs.

**A. Cost per Unit of Each Part:**

*   **Raw Material Costs:**
    *   Steel: 10 monetary units/unit
    *   Aluminum: 8 monetary units/unit
    *   Plastic: 12 monetary units/unit
*   **Labor Cost:** 15 monetary units/hour
*   **Machine Cost:** 20 monetary units/hour

**B. Calculating Total Cost for Each Part Type:**

*   **Cost of one Part A (Body):**
    *   Materials: (5 units Steel * 10) + (3 units Plastic * 12) = 50 + 36 = **86**
    *   Machine Time: 2 hours * 20/hour = **40**
    *   Labor Time: The problem states a production time of 2 hours. Assuming this time requires both a machine and a laborer simultaneously: 2 hours * 15/hour = **30**
    *   **Total Cost per Part A = 86 + 40 + 30 = 156**

*   **Cost of one Part B (Engine):**
    *   Materials: (10 units Steel * 10) + (2 units Aluminum * 8) = 100 + 16 = **116**
    *   Machine Time: 4 hours * 20/hour = **80**
    *   Labor Time: 4 hours * 15/hour = **60**
    *   **Total Cost per Part B = 116 + 80 + 60 = 256**

*   **Cost of one Part C (Brake System):**
    *   Materials: (4 units Steel * 10) + (6 units Plastic * 12) = 40 + 72 = **112**
    *   Machine Time: 3 hours * 20/hour = **60**
    *   Labor Time: 3 hours * 15/hour = **45**
    *   **Total Cost per Part C = 112 + 60 + 45 = 217**

**C. Final Objective Function:**

The function to minimize, `Z`, is the total cost based on the number of units produced:

**Minimize Z = 156 * `x_A` + 256 * `x_B` + 217 * `x_C`**

---

### **3. Constraints**

These are the limitations that any valid solution must respect.

**A. Raw Material Constraints:**

*   **Steel:** The total steel used cannot exceed the available 200 units.
    `5*x_A + 10*x_B + 4*x_C ≤ 200`
*   **Plastic:** The total plastic used cannot exceed the available 150 units.
    `3*x_A + 6*x_C ≤ 150`
*   **Aluminum:** The total aluminum used cannot exceed the available 100 units.
    `2*x_B ≤ 100`

**B. Resource Time Constraints:**

*   **Machine Hours:** Total machine time used cannot exceed the available 800 hours/week.
    `2*x_A + 4*x_B + 3*x_C ≤ 800`
*   **Labor Hours:** Total labor time used cannot exceed the available 1,000 hours/week. (Based on the same production time assumption).
    `2*x_A + 4*x_B + 3*x_C ≤ 1000`
    *(Note: The machine hour constraint is stricter, making this labor constraint redundant. If `2*x_A + 4*x_B + 3*x_C` is less than 800, it is automatically less than 1000.)*

**C. Market Demand Constraints:**

The factory must produce at least the minimum required by the market.

*   **Part A:** `x_A ≥ 40`
*   **Part B:** `x_B ≥ 30`
*   **Part C:** `x_C ≥ 20`

---

### **Application in an Evolutionary Algorithm (EA)**

This problem can be solved using an EA like a Genetic Algorithm (GA).

1.  **Representation (Chromosome):** A potential solution is a vector of three integers: `[x_A, x_B, x_C]`.
    *   *Example:* A chromosome could be `[45, 32, 25]`.

2.  **Fitness Function:** Since EAs typically maximize fitness, and our goal is to minimize cost `Z`, the fitness function can be defined as `1/Z` or `(A_Large_Number - Z)`. However, we must also handle the constraints. The most common way is using a **penalty method**.

    *   The fitness function calculates the cost `Z` for a given chromosome `[x_A, x_B, x_C]`.
    *   It then checks if any constraints are violated.
    *   If a constraint is violated, a large penalty is added to the cost `Z`. This makes "illegal" solutions have a very high cost (and thus very low fitness), so they are unlikely to survive to the next generation.
    *   **Example Penalized Cost Function:**
        `Penalized_Z = Z + P₁ * max(0, 5*x_A + 10*x_B + 4*x_C - 200) + P₂ * max(0, 2*x_A + 4*x_B + 3*x_C - 800) + ...` (and so on for all constraints). `P₁, P₂` are large penalty constants.

3.  **Evolutionary Process:**
    *   **Initialization:** Create an initial population of random chromosomes (e.g., random integers for `x_A, x_B, x_C` that are within a reasonable range).
    *   **Selection:** Select parent chromosomes based on their fitness (lower penalized cost is better).
    *   **Crossover & Mutation:** Apply operators like single-point crossover and integer-based mutation to create new offspring.
    *   **Termination:** Repeat the process for a set number of generations or until the best solution found no longer improves. The final best chromosome is the proposed optimal production plan.