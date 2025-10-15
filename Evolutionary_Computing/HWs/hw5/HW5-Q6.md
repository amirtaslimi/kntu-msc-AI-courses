### 1. Problem Formulation


**Decision Variables:**
*   Let `x` be the number of "University Tours" to be offered.
*   Let `y` be the number of "Promotional Announcements" to be made.

**Objective Functions:**
The goal is to maximize two quantities: the number of sponsors and the number of applicants.
*   **Maximize Sponsors (S):** `S = 4x + 6y`
*   **Maximize Applicants (A):** `A = 10x + 2y`

**Constraints:**
The university has limited resources in terms of time and cost.
*   **Time Constraint:** The total time cannot exceed 256 units.
    `32x + 16y ≤ 256`
*   **Cost Constraint:** The total cost cannot exceed 2600 units.
    `100x + 500y ≤ 2600`
*   **Non-negativity Constraints:** The number of services cannot be negative.
    `x ≥ 0`
    `y ≥ 0`

To make the constraints easier to graph, we can simplify them:
*   Time: `32x + 16y ≤ 256`  (Divide by 16)  =>  `2x + y ≤ 16`
*   Cost: `100x + 500y ≤ 2600` (Divide by 100) => `x + 5y ≤ 26`

So, the complete model is:

**Maximize:**
1.  `S = 4x + 6y`
2.  `A = 10x + 2y`

**Subject to:**
1.  `2x + y ≤ 16`
2.  `x + 5y ≤ 26`
3.  `x ≥ 0`
4.  `y ≥ 0`

---

### 2. Draw the Feasible Region

To draw the feasible region, we will plot the constraint lines on a graph.

**Constraint 1: `2x + y = 16`**
*   If `x = 0`, then `y = 16`. (Point: (0, 16))
*   If `y = 0`, then `2x = 16`, so `x = 8`. (Point: (8, 0))

**Constraint 2: `x + 5y = 26`**
*   If `x = 0`, then `5y = 26`, so `y = 5.2`. (Point: (0, 5.2))
*   If `y = 0`, then `x = 26`. (Point: (26, 0))

The feasible region is the area bounded by these lines and the axes (`x ≥ 0, y ≥ 0`), as shown in the graph below.



The vertices (corner points) of this feasible region are the potential optimal solutions. Let's find them:
*   **Point A:** The origin, (0, 0).
*   **Point B:** The y-intercept of the line `x + 5y = 26`, which is (0, 5.2).
*   **Point C:** The x-intercept of the line `2x + y = 16`, which is (8, 0).
*   **Point D:** The intersection of the two lines `2x + y = 16` and `x + 5y = 26`.
    *   From `2x + y = 16`, we get `y = 16 - 2x`.
    *   Substitute this into the second equation:
        `x + 5(16 - 2x) = 26`
        `x + 80 - 10x = 26`
        `-9x = -54`
        `x = 6`
    *   Now find y:
        `y = 16 - 2(6) = 16 - 12 = 4`
    *   So, **Point D is (6, 4)**.

The vertices of the feasible region are **A(0, 0), B(0, 5.2), C(8, 0), and D(6, 4)**.

---
![[Pasted image 20250910023251.png]]
### 3. Find at Least One Optimal Point

Since we have two objective functions, we will evaluate both at each vertex to see which point maximizes each objective.

| Vertex | Coordinates (x, y) | Sponsors (S = 4x + 6y) | Applicants (A = 10x + 2y) |
| :--- | :--- | :--- | :--- |
| A | (0, 0) | `4(0) + 6(0) = 0` | `10(0) + 2(0) = 0` |
| B | (0, 5.2) | `4(0) + 6(5.2) = 31.2` | `10(0) + 2(5.2) = 10.4` |
| C | (8, 0) | `4(8) + 6(0) = 32` | `10(8) + 2(0) = 80` |
| **D** | **(6, 4)** | `4(6) + 6(4) = 24 + 24 = 48` | `10(6) + 2(4) = 60 + 8 = 68` |

**Analysis of Results:**
*   To **maximize the number of sponsors (S)**, the optimal point is **D (6, 4)**, which yields **48 sponsors**. (Offering 6 university tours and 4 promotional announcements).
*   To **maximize the number of applicants (A)**, the optimal point is **C (8, 0)**, which yields **80 applicants**. (Offering 8 university tours and 0 promotional announcements).

### Conclusion

The question asks for "at least one optimal point." Since this is a multi-objective problem, there is no single point that maximizes both objectives simultaneously. The optimal choice depends on the university's priority.

*   **Optimal Point 1 (for Sponsors):** The point **(6, 4)** is optimal if the primary goal is to maximize sponsors.
*   **Optimal Point 2 (for Applicants):** The point **(8, 0)** is optimal if the primary goal is to maximize applicants.

Both **(6, 4)** and **(8, 0)** are valid optimal points for this problem, each optimizing one of the two objectives. These points are known as "Pareto optimal" solutions because you cannot improve one objective without worsening the other.