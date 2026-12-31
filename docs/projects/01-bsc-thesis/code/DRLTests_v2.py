import math
from pathlib import Path
from typing import List, Dict, Tuple, Union

import numpy as np

from recursivelogit_v2 import Graph, RecursiveLogit

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

try:
    from tqdm import tqdm
except ImportError:
    tqdm = None


def run_discounted_recursive_logit(
    graph: Graph,
    link_costs: np.ndarray,
    origin: int,
    destination: int,
    discount_factors: List[float],
    mu: float = 1.0,
    max_iterations: int = 200,
    tolerance: float = 1e-10,
    show_progress: bool = True,
) -> Dict[float, Union[Tuple[np.ndarray, np.ndarray], Exception]]:
    """Run discounted recursive logit for a list of discount factors.

    Returns a dictionary keyed by discount factor. Values are either
    (turn_probabilities, value_functions) or the exception that occurred.
    """
    results: Dict[float, Union[Tuple[np.ndarray, np.ndarray], Exception]] = {}
    iterator = discount_factors

    if show_progress and tqdm is not None:
        iterator = tqdm(discount_factors, desc="Discount factor", unit="gamma")

    for gamma in iterator:
        rl = RecursiveLogit(graph, mu=mu, link_costs=link_costs)
        try:
            turn_probabilities, value_functions = rl.compute_turn_probabilities_with_discount(
                origin,
                destination,
                discount_factor=gamma,
                max_iterations=max_iterations,
                tolerance=tolerance,
            )
            results[gamma] = (turn_probabilities, value_functions)
        except Exception as exc:
            results[gamma] = exc

    return results


def generate_discount_factors(start: float, stop: float, step: float) -> List[float]:
    """Generate a list of discount factors in a specified range."""
    if not 0 < start <= stop <= 1.0:
        raise ValueError("Discount factor range must satisfy 0 < start <= stop <= 1.0")
    if step <= 0:
        raise ValueError("Step must be positive.")

    factors = np.arange(start, stop + step / 2.0, step)
    return [float(round(gamma, 12)) for gamma in factors]


def generate_discount_factors_by_count(start: float, stop: float, count: int) -> List[float]:
    """Generate a list of discount factors with a fixed number of points."""
    if not 0 < start <= stop <= 1.0:
        raise ValueError("Discount factor range must satisfy 0 < start <= stop <= 1.0")
    if count < 2:
        raise ValueError("Count must be at least 2.")

    factors = np.linspace(start, stop, count)
    return [float(round(gamma, 12)) for gamma in factors]


def load_graph_from_file(graph_file: Union[str, Path]):
    """Load graph, link costs, origin and destination from a .graph file."""
    graph_file = Path(graph_file)
    if not graph_file.exists():
        raise FileNotFoundError(f"Graph file not found: {graph_file}")

    graph, link_costs, origin, destination, labels = Graph.from_edge_cost_file(str(graph_file))
    return graph, link_costs, origin, destination, labels


def extract_edge_probabilities(
    results: Dict[float, Union[Tuple[np.ndarray, np.ndarray], Exception]],
    edge_index: int,
) -> Tuple[List[float], List[float]]:
    """Extract the turn probability for a single edge across discount factors."""
    gammas = []
    probabilities = []

    for gamma in sorted(results.keys()):
        result = results[gamma]
        if isinstance(result, Exception):
            continue
        turn_probabilities, _ = result
        gammas.append(gamma)
        probabilities.append(float(turn_probabilities[edge_index]))

    return gammas, probabilities


def compute_link_z_values(
    graph: Graph,
    link_costs: np.ndarray,
    value_functions: np.ndarray,
    discount_factor: float,
    mu: float = 1.0,
) -> np.ndarray:
    """Compute the unnormalized link Z values for each edge under a discount run."""
    z_values = np.zeros(graph.edges)
    inc = graph.incidence.toarray()

    for node in range(graph.nodes):
        outgoing = np.where(inc[node, :] == 1)[0]
        if len(outgoing) == 0:
            continue

        edge_heads = np.array([np.where(inc[:, edge] == -1)[0][0] for edge in outgoing])
        utilities = - 1/mu * (link_costs[outgoing] + discount_factor * value_functions[edge_heads])
        z_values[outgoing] = np.exp(utilities)

    return z_values


def plot_edge_probability_vs_gamma(
    gammas: List[float],
    probabilities: List[float],
    edge_label: str = "edge",
    title: str = None,
    output_path: Union[str, Path] = None,
) -> None:
    """Plot a single edge's turn probability as a function of discount factor."""
    if plt is None:
        raise RuntimeError(
            "matplotlib is required to plot results. Install it with `pip install matplotlib`."
        )

    if title is None:
        title = f"Turn probability of {edge_label} vs discount factor"

    plt.figure(figsize=(10, 5))
    plt.plot(gammas, probabilities, marker=".", linestyle="-", color="tab:blue")
    plt.title(title)
    plt.xlabel("Discount factor (gamma)")
    plt.ylabel(f"Turn probability of {edge_label}")
    # Force y-axis into probability range [0, 1]
    plt.ylim(0.0, 1.0)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    if output_path is not None:
        plt.savefig(str(output_path), dpi=200)
        print(f"Saved plot to {output_path}")
    else:
        plt.show()


def run_and_plot_edge_probability_for_graph(
    graph_file: Union[str, Path],
    edge_index: int,
    start: float = 0.8,
    stop: float = 1.0,
    count: int = 1000,
    mu: float = 1.0,
    max_iterations: int = 200,
    tolerance: float = 1e-10,
    output_path: Union[str, Path] = None,
    show_progress: bool = True,
) -> Dict[float, Union[Tuple[np.ndarray, np.ndarray], Exception]]:
    """Run discounted recursive logit for a graph and plot a single edge's results."""
    graph, link_costs, origin, destination, labels = load_graph_from_file(graph_file)
    discount_factors = generate_discount_factors_by_count(start, stop, count)
    results = run_discounted_recursive_logit(
        graph,
        link_costs,
        origin,
        destination,
        discount_factors,
        mu=mu,
        max_iterations=max_iterations,
        tolerance=tolerance,
        show_progress=show_progress,
    )

    gammas, probabilities = extract_edge_probabilities(results, edge_index)
    edge_label = labels[edge_index] if labels and edge_index < len(labels) else f"e{edge_index}"
    plot_edge_probability_vs_gamma(
        gammas,
        probabilities,
        edge_label=f"{edge_label} ({edge_index})",
        output_path=output_path,
    )
    return results


def print_discounted_results(
    results: Dict[float, Union[Tuple[np.ndarray, np.ndarray], Exception]],
    labels: List[str] = None,
) -> None:
    """Print turn probability results for each discount factor."""
    for gamma, result in results.items():
        print(f"\nDiscount factor gamma = {gamma}")
        print("-" * 50)
        if isinstance(result, Exception):
            print(f"  ERROR: {result}")
            continue

        turn_probabilities, value_functions = result
        for idx, prob in enumerate(turn_probabilities):
            label = labels[idx] if labels is not None and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {prob:.10f}")

        print("\n  Node value functions:")
        for node_idx, value in enumerate(value_functions):
            print(f"    V({node_idx}): {value:.10f}")


def run_discounted_range_on_graph(
    graph_file: Union[str, Path],
    start: float = 0.8,
    stop: float = 1.0,
    step: float = 0.01,
    mu: float = 1.0,
    max_iterations: int = 200,
    tolerance: float = 1e-10,
    show_progress: bool = True,
) -> Dict[float, Union[Tuple[np.ndarray, np.ndarray], Exception]]:
    """Load a graph from file and run discounted recursive logit on a range of gammas."""
    graph, link_costs, origin, destination, labels = load_graph_from_file(graph_file)
    discount_factors = generate_discount_factors(start, stop, step)
    results = run_discounted_recursive_logit(
        graph,
        link_costs,
        origin,
        destination,
        discount_factors,
        mu=mu,
        max_iterations=max_iterations,
        tolerance=tolerance,
        show_progress=show_progress,
    )
    print_discounted_results(results, labels=labels)
    return results


def compare_discount_vs_original(
    graph_file: Union[str, Path],
    discount_factors: List[float],
    mu: float = 1.0,
    max_iterations: int = 200,
    tolerance: float = 1e-10,
    show_progress: bool = True,
    print_edges: List[str] = None,
) -> Dict[float, Dict[str, Union[np.ndarray, np.ndarray, Exception]]]:
    """Compare discounted recursive logit (for given gammas) against the
    original recursive logit computed via matrix inversion when I - M is invertible.

    Returns a dict keyed by gamma with entries containing:
      - 'discount_turns': np.ndarray or Exception
      - 'discount_values': np.ndarray or Exception
      - 'baseline_turns': np.ndarray (only present if invertible)
      - 'turns_diff': np.ndarray (discount_turns - baseline_turns) when available
      - 'values_diff': np.ndarray (discount_values - base_values) when available
    """
    graph, link_costs, origin, destination, labels = load_graph_from_file(graph_file)
    rl = RecursiveLogit(graph, mu=mu, link_costs=link_costs)

    results: Dict[float, Dict[str, Union[np.ndarray, Exception]]] = {}

    # Check if I - M is invertible via matrix inversion routine
    
    # BUG
    # try:
    baseline_turns = rl.compute_turn_fractions_matrix(origin, destination)
    # except Exception as exc:
    #     print(f"Matrix inversion failed (I - M not invertible): {exc}")
    #     return {}

    # Get baseline value functions via discount factor = 1.0
    try:
        _, base_values = rl.compute_turn_probabilities_with_discount(
            origin, destination, discount_factor=1.0, max_iterations=max_iterations, tolerance=tolerance
        )
    except Exception:
        base_values = None

    for gamma in discount_factors:
        entry: Dict[str, Union[np.ndarray, Exception]] = {}
        try:
            disc_turns, disc_values = rl.compute_turn_probabilities_with_discount(
                origin,
                destination,
                discount_factor=gamma,
                max_iterations=max_iterations,
                tolerance=tolerance,
            )
            entry["discount_turns"] = disc_turns
            entry["discount_values"] = disc_values
            entry["baseline_turns"] = baseline_turns

            # Differences
            try:
                entry["turns_diff"] = disc_turns - baseline_turns
            except Exception:
                entry["turns_diff"] = Exception("Could not compute turns difference")

            if base_values is not None:
                try:
                    entry["values_diff"] = disc_values - base_values
                except Exception:
                    entry["values_diff"] = Exception("Could not compute values difference")
            else:
                entry["values_diff"] = Exception("Baseline value functions unavailable")

        except Exception as exc:
            entry["discount_turns"] = exc
            entry["discount_values"] = exc

        results[gamma] = entry

        # Print a concise comparison summary
        print(f"\nComparison for gamma = {gamma}")
        if isinstance(entry.get("discount_turns"), Exception):
            print(f"  ERROR computing discounted model: {entry['discount_turns']}")
            continue

        disc_turns = entry["discount_turns"]
        disc_values = entry["discount_values"]
        baseline_turns = entry.get("baseline_turns")

        print("  Turn fractions (discount model):")
        for idx, val in enumerate(disc_turns):
            label = (
                labels[idx]
                if labels is not None and idx < len(labels) and labels[idx] is not None
                else f"e{idx}"
            )
            base_val = baseline_turns[idx] if baseline_turns is not None else None
            diff = val - base_val if base_val is not None else None
            if base_val is None:
                print(f"    {label}: {float(val):.8f} (baseline: unavailable)")
            else:
                print(
                    f"    {label}: {float(val):.8f} (baseline: {float(base_val):.8f}, diff: {float(diff):+.8f})"
                )

        if not isinstance(entry.get("values_diff"), Exception):
            print("  Node value function differences (discount - baseline_gamma1.0):")
            for node_idx, dv in enumerate(entry["values_diff"]):
                print(f"    V({node_idx}): {dv:+.8f}")
        else:
            print(f"  Value differences unavailable: {entry['values_diff']}")

    return results


def run_cycle1_test(root_dir: Union[str, Path] = None, mu: float = 1.0) -> None:
    """Run the previous main test for cycle1.graph (extracted from __main__)."""
    root_dir = Path(__file__).resolve().parent if root_dir is None else Path(root_dir)
    cycle_graph = root_dir / "graphs" / "cycle1.graph"
    edge_index = 2  # edge 2 -> 1 in cycle1.graph

    print("Running discounted recursive logit for cycle1.graph")
    print(f"Graph file: {cycle_graph}")
    print(f"Edge index: {edge_index} (expected 2 -> 1)")

    # Get the minimum utility first
    graph, link_costs, origin, destination, labels = load_graph_from_file(cycle_graph)
    max_cost = float(np.max(link_costs))
    print(f"Maximum cost: {max_cost:.6f}")

    # Include max_cost in filename
    output_filename = f"DRLTestGraphs/cycle1_edge2_to_1_probability_maxc{max_cost:.4f}.png"
    output_path = root_dir / output_filename

    results = run_and_plot_edge_probability_for_graph(
        cycle_graph,
        edge_index=edge_index,
        start=0.0001,
        stop=1.0,
        count=1000,
        mu=1.0,
        max_iterations=200,
        tolerance=1e-10,
        output_path=output_path,
    )

    # Print the first and last turn probability produced for the test edge.
    sorted_gammas = sorted(results.keys())
    first_gamma = sorted_gammas[0]
    last_gamma = sorted_gammas[-1]

    first_result = results[first_gamma]
    last_result = results[last_gamma]

    if isinstance(first_result, Exception) or isinstance(last_result, Exception):
        print("\nCould not print first/last probabilities because one of the results failed.")
    else:
        first_prob = float(first_result[0][edge_index])
        last_prob = float(last_result[0][edge_index])
        print(f"\nFirst turn probability at gamma={first_gamma}: {first_prob:.10f}")
        print(f"Last turn probability at gamma={last_gamma}: {last_prob:.10f}")

        first_z = compute_link_z_values(graph, link_costs, first_result[1], first_gamma, mu=mu)
        last_z = compute_link_z_values(graph, link_costs, last_result[1], last_gamma, mu=mu)

        print("\nFirst Z values per link:")
        for idx, z in enumerate(first_z):
            label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {z:.10f}")

        print("\nLast Z values per link:")
        for idx, z in enumerate(last_z):
            label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {z:.10f}")

    print("\nCompleted discounted recursive logit test run.")
    print(f"Plot saved to {output_filename}")


def run_triangle_test(filename: str, root_dir: Union[str, Path] = None, mu: float = 1.0, print_edges: List[str] = None) -> None:
    """Run a test for triangle.graph: check invertibility and print/plot requested values.

    Prints first/last turn probabilities and Z values (like cycle1 test) and plots
    turn fractions for edges 'cb', 'dc', 'db' and the quantity 1 - de when available.
    """
    root_dir = Path(__file__).resolve().parent if root_dir is None else Path(root_dir)
    tri_graph = root_dir / "graphs" / filename

    print("\nRunning test")
    print(f"Graph file: {tri_graph}")

    graph, link_costs, origin, destination, labels = load_graph_from_file(tri_graph)
    max_cost = float(np.max(link_costs))
    drl_dir = root_dir / "DRLTestGraphs"
    drl_dir.mkdir(parents=True, exist_ok=True)
    output_filename = f"{tri_graph.stem}_discounted_recursive_logit_maxc{max_cost:.4f}_mu{mu}.png"
    output_path = drl_dir / output_filename

    # TODO: Mu set to 5 since gernt says probability towards destination becomes negative for mu > 4.33
    rl = RecursiveLogit(graph, mu=mu, link_costs=link_costs)

    # Check invertibility of I - M
    # BUG
    # try:
    baseline_turns = rl.compute_turn_fractions_matrix(origin, destination)
    invertible = True
    print("I - M is invertible: using matrix-based baseline turn fractions.")
    # except Exception as exc:
    #     baseline_turns = None
    #     invertible = False
    #     print(f"I - M not invertible: {exc}")

    # Run discounted range (same parameters as cycle1 test)
    discount_factors = generate_discount_factors_by_count(0.0001, 1.0, 10000)
    results = run_discounted_recursive_logit(
        graph,
        link_costs,
        origin,
        destination,
        discount_factors,
        mu=mu,
        max_iterations=500,
        tolerance=1e-10,
        show_progress=True,
    )
    
    # RESULTS PRINTING

    sorted_gammas = sorted(results.keys())
    first_gamma = sorted_gammas[0]
    last_gamma = sorted_gammas[-1]

    first_result = results[first_gamma]
    last_result = results[last_gamma]

    if isinstance(first_result, Exception) or isinstance(last_result, Exception):
        print("\nCould not print first/last probabilities because one of the results failed.")
    else:
        print(f"\nFirst turn probabilities at gamma={first_gamma}:")
        for idx, prob in enumerate(first_result[0]):
            label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {prob:.10f}")

        print(f"\nLast turn probabilities at gamma={last_gamma}:")
        for idx, prob in enumerate(last_result[0]):
            label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {prob:.10f}")

        if invertible and baseline_turns is not None:
            print("\nComparison of last discounted turn fractions vs matrix inversion baseline:")
            print(f"{'edge':<12}{'discounted':>15}{'baseline':>15}{'diff':>15}")
            print("" + "-" * 57)
            for idx, discounted_val in enumerate(last_result[0]):
                label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
                baseline_val = baseline_turns[idx]
                diff = discounted_val - baseline_val
                print(f"{label:<12}{discounted_val:15.10f}{baseline_val:15.10f}{diff:15.10f}")

        first_z = compute_link_z_values(graph, link_costs, first_result[1], first_gamma, mu=mu)
        last_z = compute_link_z_values(graph, link_costs, last_result[1], last_gamma, mu=mu)

        print("\nFirst Z values per link:")
        for idx, z in enumerate(first_z):
            label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {z:.10f}")

        print("\nLast Z values per link:")
        for idx, z in enumerate(last_z):
            label = labels[idx] if labels and idx < len(labels) else f"e{idx}"
            print(f"  {label}: {z:.10f}")

    # Plot turn fractions over discount factors for arcs de, cb, db, and dc.
    if plt is None:
        print("matplotlib not available: cannot plot turn fractions.")
        return

    if labels is None:
        print("No edge labels available: cannot identify de/cb/db/dc arcs.")
        return

    edge_map = {}
    for idx, lbl in enumerate(labels):
        if isinstance(lbl, str):
            normalized = lbl.strip().lower()
            edge_map[normalized] = idx

    # request_order = ["ab", "ad", "af"]
    plotted = False
    plt.figure(figsize=(10, 5))
    
    if print_edges is not None:
        for label_key in print_edges:
            if label_key in edge_map:
                idx = edge_map[label_key]
                gammas, probs = extract_edge_probabilities(results, idx)
                if not gammas:
                    continue
                plt.plot(gammas, probs, marker='.', linestyle='-', label=labels[idx])
                plotted = True
            else:
                print(f"Warning: edge label '{label_key}' not found in triangle.graph")

        if not plotted:
            print("No requested arcs found for plotting. Available labels:", labels)
            return

    plt.title(f"Turn fractions vs discount factor for {', '.join(print_edges)} (utility=-{max_cost:.4f}, mu={mu})")
    plt.xlabel("Discount factor (gamma)")
    plt.ylabel("Turn fraction")
    # Force y-axis into [0, 1]
    plt.ylim(0.0, 1.0)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.4)
    plt.tight_layout()
    plt.savefig(str(output_path), dpi=200)
    print(f"Saved plot to {output_path}")
    plt.show()


if __name__ == "__main__":
    # Run the extracted cycle1 test, then the triangle test
    # run_cycle1_test()
    # Run triangle test (will fail if graphs/triangle.graph does not exist)
    try:
        run_triangle_test("gernt_noninvertible.graph", print_edges=["af", "ab"], mu=3)
    except FileNotFoundError as exc:
        print(f"Skipping triangle test: {exc}")
