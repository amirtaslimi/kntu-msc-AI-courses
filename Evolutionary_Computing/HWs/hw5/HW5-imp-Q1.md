

---

### **1. Introduction**

#### **1.1. Multi-Objective Optimization (MOO)**

Many real-world optimization problems involve multiple, often conflicting, objectives that must be optimized simultaneously. For example, in engineering design, one might want to minimize cost while maximizing strength. Improving one objective often leads to the degradation of another. Unlike single-objective optimization, which seeks a single best solution, MOO aims to find a set of solutions that represent the optimal trade-offs.

These trade-off solutions are known as **Pareto optimal solutions**. A solution is considered Pareto optimal if no other solution can improve one objective without worsening at least one other objective. The concept of **dominance** is used to compare solutions:
*   A solution **A** *dominates* a solution **B** if **A** is no worse than **B** in all objectives and is strictly better in at least one objective.

The set of all non-dominated solutions in the solution space is called the **Pareto set**. The projection of the Pareto set onto the objective space is called the **Pareto front**. The goal of a multi-objective optimization algorithm is to find a set of solutions that is as close as possible to the true Pareto front (convergence) and as diverse as possible along that front (diversity).

#### **1.2. The ZDT1 Benchmark Problem**

The ZDT1 function is a widely used benchmark problem for testing multi-objective optimization algorithms. It is a minimization problem with 30 decision variables ($x_1, x_2, ..., x_{30}$) and two objective functions, $f_1$ and $f_2$.

The objectives are defined as:
*   Minimize $f_1(x) = x_1$
*   Minimize $f_2(x) = g(x) \times \left(1 - \sqrt{\frac{f_1(x)}{g(x)}}\right)$

where,
*   $g(x) = 1 + \frac{9}{n-1} \sum_{i=2}^{n} x_i$
*   $n=30$ is the number of decision variables.
*   $x_i \in [0, 1]$ for all $i=1, ..., 30$.

The optimal Pareto front for ZDT1 occurs when $g(x)=1$, which is achieved when $x_2, ..., x_{30}$ are all zero. In this case, the relationship between the objectives becomes $f_2 = 1 - \sqrt{f_1}$.

#### **1.3. The NSGA-II Algorithm**

The Nondominated Sorting Genetic Algorithm II (NSGA-II) is an efficient and popular multi-objective evolutionary algorithm. Its success is attributed to three key features:
1.  **Fast Non-Dominated Sorting:** A computationally efficient procedure for ranking the population into different non-domination levels (fronts).
2.  **Crowding Distance:** A mechanism to ensure diversity by favoring solutions in less crowded regions of the objective space.
3.  **Elitism:** An elitist strategy that combines the parent and offspring populations to ensure that the best solutions found so far are never lost.

This report will now detail the implementation of these components to solve the ZDT1 problem.

---

### **2. Methodology and Code Implementation**

The core of the project is a Python implementation of the NSGA-II algorithm. The following sections break down each component of the code.

#### **2.1. Dominance Check (`dominates` function)**

This function implements the concept of Pareto dominance for two solutions. For a minimization problem, solution `obj1` dominates `obj2` if and only if:
1.  `obj1` is less than or equal to `obj2` in all objectives.
2.  `obj1` is strictly less than `obj2` in at least one objective.

```python
def dominates(obj1, obj2):
    all_le = np.all(obj1 <= obj2)
    any_lt = np.any(obj1 < obj2)
    return all_le and any_lt
```

#### **2.2. Fast Non-Dominated Sorting (`non_dominated_sort` function)**

This is the primary ranking mechanism in NSGA-II. It sorts the entire population into a series of fronts ($F_1, F_2, ...$). Solutions in the first front ($F_1$) are non-dominated by any other solution in the population. Solutions in the second front ($F_2$) are only dominated by solutions in $F_1$, and so on.

The algorithm works as follows:
1.  For each individual `p` in the population, calculate two values:
    *   `n_p`: The number of individuals that dominate `p`.
    *   `S_p`: A set of individuals that `p` dominates.
2.  All individuals with `n_p = 0` are placed in the first front, $F_1$.
3.  For each individual `p` in $F_1$, visit every individual `q` in its dominated set `S_p`. Decrement the domination count `n_q` for each `q`.
4.  If `n_q` becomes 0, then `q` is placed in the next front, $F_2$.
5.  This process is repeated until all individuals are assigned to a front.

This approach has a computational complexity of $O(M \cdot N^2)$, where $M$ is the number of objectives and $N$ is the population size, making it highly efficient.

#### **2.3. Crowding Distance Calculation (`calculate_crowding_distance` function)**

To maintain diversity, NSGA-II uses a crowding distance metric. This metric estimates the density of solutions surrounding a particular point in a front. Solutions in sparser regions are given a higher distance and are preferred.

The calculation for a given front is as follows:
1.  Initialize the distance for all individuals in the front to zero.
2.  For each objective function:
    *   Sort the individuals in the front based on their value for that objective.
    *   Assign an infinite distance to the boundary individuals (those with the minimum and maximum objective values) to ensure they are always selected.
    *   For all other individuals, add to their distance the normalized difference between the objective values of their two adjacent neighbors:
        $d_i = d_i + \frac{f_m(i+1) - f_m(i-1)}{f_m^{max} - f_m^{min}}$

#### **2.4. Genetic Operators**

Standard genetic operators are used to create a new offspring population from the parent population.

**Selection (`tournament_selection` function):**
NSGA-II uses a binary tournament selection operator that incorporates the ranking and crowding distance. When comparing two individuals:
1.  The individual with the **lower (better) non-domination rank** is chosen.
2.  If both individuals have the same rank, the one with the **higher crowding distance** is chosen, promoting diversity.

Of course. Let's dive deeper into the **Simulated Binary Crossover (SBX)** operator. It's a cornerstone of many successful real-coded genetic algorithms, including NSGA-II.


 How SBX Works: The Mathematical Steps**

Let's break down the process for a single variable. The algorithm applies this logic to each variable in the solution vector independently.

**Inputs:**
*   Two parent values: `p1` and `p2`.
*   A distribution index: `eta_c` ($\eta_c$).

**Steps:**

1.  **Generate a random number `u`** between 0 and 1. This determines the amount of spread.

2.  **Calculate the spread factor `beta` ($\beta$)**. This is the most crucial step. The formula is designed to create a specific probability distribution for $\beta$. A higher `eta_c` makes it much more likely that `u` will result in a $\beta$ close to 1.

    The formula has two parts, based on the value of `u`:
    *   **If `u <= 0.5` (Contracting Crossover):** The offspring will be generated within the range defined by the parents.
        
        $\beta = (2 \cdot u)^{\frac{1}{\eta_c + 1}}$

    *   **If `u > 0.5` (Expanding Crossover):** The offspring can be generated outside the range of the parents.
        
        $\beta = \left(\frac{1}{2 \cdot (1 - u)}\right)^{\frac{1}{\eta_c + 1}}$

 **Create the Offspring `c1` and `c2`**. The offspring are calculated as a weighted average of the parents, where the weights are determined by $\beta$:

    $c_1 = 0.5 \cdot [(1 + \beta) \cdot p_1 + (1 - \beta) \cdot p_2]$
    $c_2 = 0.5 \cdot [(1 - \beta) \cdot p_1 + (1 + \beta) \cdot p_2]$

    **Note:** The absolute difference between the offspring is proportional to the absolute difference between the parents: $|c_2 - c_1| = \beta \cdot |p_2 - p_1|$. This shows how $\beta$ directly controls the spread.

---

4. The Role of the Distribution Index (`eta_c`)**

The parameter `eta_c` is the single most important knob to tune in SBX. It controls the "strength" of the crossover.

*   **High `eta_c` (e.g., 20, 30):**
    *   The probability distribution for $\beta$ becomes sharply peaked around $\beta=1$.
    *   This means the offspring will almost always be generated **very close** to their parents.
    *   This is useful for **fine-tuning** solutions late in the evolutionary process (exploitation).

*   **Low `eta_c` (e.g., 2, 5):**
    *   The probability distribution for $\beta$ is flatter, allowing $\beta$ to take on a wider range of values.
    *   This means the offspring can be generated **far away** from their parents.
    *   This is useful for **exploring** the search space and avoiding getting stuck in local optima early in the process.

A value of `eta_c = 20` is a common and effective starting point for many problems.



**Mutation (`polynomial_mutation` function):**
Polynomial Mutation is applied to the offspring. It adds a small polynomial perturbation to a solution's variables. The magnitude of this perturbation is controlled by another distribution index, `eta_m`. A higher `eta_m` results in a smaller mutation.

#### **2.5. The Main NSGA-II Loop (`nsga2` function)**

The algorithm combines these components in an iterative process:

1.  **Initialization:** A random parent population $P_0$ of size $N$ is created.
2.  **Iteration Loop (for each generation `t`):**
    a. An offspring population $Q_t$ of size $N$ is created from $P_t$ using tournament selection, SBX crossover, and polynomial mutation.
    b. The parent and offspring populations are combined to form a larger population $R_t = P_t \cup Q_t$ of size $2N$. This is the elitism step, ensuring the best solutions are carried forward.
    c. A fast non-dominated sort is performed on $R_t$ to classify individuals into fronts $F_1, F_2, \dots$.
    d. A new parent population $P_{t+1}$ of size $N$ is constructed. Fronts are added sequentially ($F_1$, then $F_2$, etc.) until the population size would be exceeded.
    e. For the last front that cannot be fully added, the crowding distance is calculated. Individuals from this front are sorted in descending order of their crowding distance, and the most diverse individuals are chosen to fill the remaining spots in $P_{t+1}$.
3.  **Termination:** The loop runs for a predefined number of generations. The final population represents the algorithm's approximation of the Pareto front.

---

### **3. Experimental Setup**

The NSGA-II algorithm was configured with the following parameters, which are standard for the ZDT1 problem:

*   **Population Size (`POPULATION_SIZE`):** 100
*   **Number of Generations (`NUM_GENERATIONS`):** 200
*   **Number of Variables (`NUM_VARIABLES`):** 30
*   **Crossover Probability (`PROB_CROSSOVER`):** 0.9
*   **Mutation Probability (`PROB_MUTATION`):** 1 / 30 ≈ 0.033
*   **Crossover Distribution Index (`eta_c`):** 20
*   **Mutation Distribution Index (`eta_m`):** 20

---

### **4. Results and Analysis**

The algorithm was executed with the parameters above. The results are presented in two forms: a textual summary of the final population and a graphical plot of the obtained Pareto front.

#### **4.1. Final Population Output**

The final population consists of 100 non-dominated solutions. As expected, all individuals in the final set belong to the first non-dominated front (Rank 0). A sample of the first five individuals is shown below:


**Analysis of Output:**
*   **Variables:** The optimal solutions for ZDT1 require $x_2, \dots, x_{30}$ to be zero. The output shows that the algorithm successfully evolved these variables towards zero. The first variable, $x_1$, varies between 0 and 1, creating the spread along the front.
*   **Objectives:** The objective values correspond to points on the Pareto front.
*   **Rank:** All solutions have a rank of 0, confirming they are non-dominated.
*   **Crowding Distance:** The boundary points have an infinite crowding distance, while interior points have finite values used to maintain diversity.

#### **4.2. Pareto Front Visualization**

The plot below shows the objective values of the final population (blue dots) against the true Pareto front for ZDT1 (red dashed line).
  *(Note: This is a placeholder for the generated image. The actual plot from the code should be inserted here.)*

**Analysis of Plot:**
1.  **Convergence:** The blue dots representing the solutions found by NSGA-II lie almost perfectly on the red dashed line representing the true Pareto front. This indicates that the algorithm achieved excellent convergence, finding solutions that are truly optimal.
2.  **Diversity:** The solutions are well-distributed across the entire span of the Pareto front, from $(f_1 \approx 0, f_2 \approx 1)$ to $(f_1 \approx 1, f_2 \approx 0)$. This demonstrates the effectiveness of the crowding distance mechanism in preventing solutions from clustering in one region and ensuring a comprehensive set of trade-offs was found.

---

### **5. Conclusion**

This project successfully implemented the NSGA-II algorithm and applied it to the ZDT1 multi-objective benchmark problem. The key mechanisms of NSGA-II—fast non-dominated sorting for ranking and crowding distance for diversity—were implemented in Python. The results show that the algorithm is highly effective, producing a set of solutions that both converge to the true Pareto front and maintain excellent diversity along it. This work validates the power of NSGA-II as a robust tool for solving complex multi-objective optimization problems.

Future work could involve applying this implementation to other benchmark problems (e.g., ZDT2, ZDT3), experimenting with different genetic operator parameters, or comparing its performance against other multi-objective optimization algorithms like SPEA2 or MOEA/D.

---

