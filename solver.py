from csp_base import CSP, conflicts, validate_data


def build_csp(data):
    """
    TODO 1:
    1. Validate input.
    2. Build initial domains.
    3. Enforce node consistency.
    4. Build the effective constraint graph.
    """
    validate_data(data)

    batteries = {robot["id"]: robot["battery"] for robot in data["robots"]}
    variables = []
    domains = {}
    stations = {}

    for task in data["tasks"]:
        task_id = task["id"]
        energy = task["energy"]

        variables.append(task_id)
        stations[task_id] = task["station"]

        domains[task_id] = [
            (robot_id, slot)
            for robot_id in task["allowed_robots"]
            if energy <= batteries[robot_id]
            for slot in task["allowed_slots"]
        ]

    neighbors = {var: [] for var in variables}
    csp = CSP(
        variables=variables,
        domains=domains,
        neighbors=neighbors,
        stations=stations,
    )

    for i, x in enumerate(variables):
        for y in variables[i + 1:]:
            has_conflict = any(
                conflicts(csp, x, val_x, y, val_y)
                for val_x in domains[x]
                for val_y in domains[y]
            )
            if has_conflict:
                neighbors[x].append(y)
                neighbors[y].append(x)

    return csp


def select_unassigned_variable(csp, assignment, domains):
    """
    TODO 2:
    Select a variable using:
    - MRV
    - Degree heuristic for ties
    - Original task order for remaining ties
    """
    order_index = {var: idx for idx, var in enumerate(csp.variables)}
    unassigned = [var for var in csp.variables if var not in assignment]

    return min(
        unassigned,
        key=lambda var: (
            len(domains[var]),
            -sum(1 for nb in csp.neighbors[var] if nb not in assignment),
            order_index[var],
        ),
    )


def order_domain_values(csp, var, assignment, domains):
    """
    TODO 3:
    Order values using LCV.

    Count the values removed from the current
    domains of unassigned neighbors.

    Preserve domain order when scores are equal.
    """
    unassigned_neighbors = [
        nb for nb in csp.neighbors[var] if nb not in assignment
    ]

    scored_values = []
    for idx, value in enumerate(domains[var]):
        eliminated = 0
        for nb in unassigned_neighbors:
            for nb_value in domains[nb]:
                if conflicts(csp, var, value, nb, nb_value):
                    eliminated += 1
        scored_values.append((eliminated, idx, value))

    scored_values.sort(key=lambda item: (item[0], item[1]))
    return [value for _, _, value in scored_values]


def is_consistent(csp, var, value, assignment):
    """
    TODO 4:
    Check binary constraints against
    already assigned neighbors.
    """
    for nb in csp.neighbors[var]:
        if nb in assignment and conflicts(csp, var, value, nb, assignment[nb]):
            return False
    return True


def forward_checking(csp, var, value, assignment, domains):
    """
    TODO 5:
    Remove incompatible values from unassigned
    neighbors after assigning var = value.

    Return:
        A new domains dictionary, or None
        if any unassigned domain becomes empty.

    Do not modify the parent domains.
    """
    new_domains = {v: list(vals) for v, vals in domains.items()}
    new_domains[var] = [value]

    for nb in csp.neighbors[var]:
        if nb not in assignment:
            filtered = [
                nb_value
                for nb_value in new_domains[nb]
                if not conflicts(csp, var, value, nb, nb_value)
            ]
            if not filtered:
                return None
            new_domains[nb] = filtered

    return new_domains


def solve_csp(csp):
    """
    TODO 6:
    Implement Backtracking Search using
    the functions defined above.

    Return:
        A complete valid assignment, or None
        if no solution exists.
    """
    if any(len(csp.domains[var]) == 0 for var in csp.variables):
        return None

    initial_domains = {var: list(vals) for var, vals in csp.domains.items()}
    assignment = {}

    def backtrack(curr_assignment, curr_domains):
        if len(curr_assignment) == len(csp.variables):
            return dict(curr_assignment)

        var = select_unassigned_variable(csp, curr_assignment, curr_domains)

        for value in order_domain_values(csp, var, curr_assignment, curr_domains):
            if is_consistent(csp, var, value, curr_assignment):
                curr_assignment[var] = value
                next_domains = forward_checking(
                    csp, var, value, curr_assignment, curr_domains
                )

                if next_domains is not None:
                    result = backtrack(curr_assignment, next_domains)
                    if result is not None:
                        return result

                del curr_assignment[var]

        return None

    return backtrack(assignment, initial_domains)
