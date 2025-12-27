import heapq

ethiopia_graph = {

    "Kartum": [("Humera", 21), ("Metema", 19)],
    "Humera": [("Kartum", 21), ("Shire", 8), ("Debarke", 9)],
    "Shire": [("Humera", 8), ("Axum", 2), ("Debarke", 4)],
    "Axum": [("Shire", 2), ("Adwa", 1)],
    "Adwa": [("Axum", 1), ("Adigrat", 4), ("Mekelle", 7)],
    "Adigrat": [("Adwa", 4), ("Asmara", 6), ("Mekelle", 4)],
    "Asmara": [("Adigrat", 6)],
    "Debarke": [("Humera", 9), ("Shire", 4), ("Gondar", 7)],
    "Metema": [("Kartum", 19), ("Gondar", 7)],
    "Gondar": [("Debarke", 7), ("Metema", 7), ("Azezo", 1)],
    "Azezo": [("Gondar", 1), ("Bahir Dar", 7)],
    "Bahir Dar": [("Azezo", 7), ("Debre Tabor", 4), ("Metekel", 11), ("Injibara", 4)],
    "Debre Tabor": [("Bahir Dar", 4), ("Lalibela", 8)],
    "Lalibela": [("Debre Tabor", 8), ("Woldia", 7)],
    "Metekel": [("Bahir Dar", 11)],
    "Injibara": [("Bahir Dar", 4), ("Finote Selam", 2)],
    "Finote Selam": [("Injibara", 2), ("Debre Markos", 3)],
    "Debre Markos": [("Finote Selam", 3), ("Debre Sina", 17)],

    "Debre Sina": [("Debre Markos", 17), ("Debre Birhan", 2), ("Kemise", 6)],
    "Debre Birhan": [("Debre Sina", 2), ("Addis Ababa", 5)],
    "Kemise": [("Debre Sina", 6), ("Dessie", 4)],
    "Dessie": [("Kemise", 4), ("Woldia", 6)],
    "Woldia": [("Dessie", 6), ("Lalibela", 7), ("Samara", 8)],
    "Samara": [("Woldia", 8), ("Alamata", 11), ("Gabi Rasu", 9)],
    "Alamata": [("Samara", 11), ("Sekota", 6)],
    "Sekota": [("Alamata", 6), ("Mekelle", 9)],
    "Mekelle": [("Sekota", 9), ("Adwa", 7)],
    "Gabi Rasu": [("Samara", 9), ("Awash", 5)],

    "Addis Ababa": [("Debre Birhan", 5), ("Ambo", 5), ("Adama", 3)],
    "Ambo": [("Addis Ababa", 5), ("Wolkite", 8), ("Nekemte", 9)],
    "Adama": [("Addis Ababa", 3), ("Matahara", 3), ("Assella", 4)],
    "Matahara": [("Adama", 3), ("Awash", 1)],
    "Awash": [("Matahara", 1), ("Chiro", 8), ("Gabi Rasu", 5)],
    "Chiro": [("Awash", 8), ("Dire Dawa", 4)],
    "Dire Dawa": [("Chiro", 4), ("Harar", 2)],
    "Harar": [("Dire Dawa", 2), ("Babile", 3)],
    "Babile": [("Harar", 3), ("Jigjiga", 3)],
    "Jigjiga": [("Babile", 3), ("Dega Habur", 5)],
    "Dega Habur": [("Jigjiga", 5), ("Kebri Dehar", 6)],
    "Kebri Dehar": [("Dega Habur", 6), ("Gode", 5)],
    "Gode": [("Kebri Dehar", 5), ("Dollo", 17)],
    "Dollo": [("Gode", 17), ("Mogadishu", 22)],
    "Mogadishu": [("Dollo", 22)],

    "Wolkite": [("Ambo", 8), ("Jimma", 8)],
    "Jimma": [("Wolkite", 8), ("Bonga", 4)],
    "Bonga": [("Jimma", 4), ("Dawro", 10)],
    "Dawro": [("Bonga", 10), ("Wolaita Sodo", 6)],
    "Wolaita Sodo": [("Dawro", 6), ("Hawassa", 4)],
    "Hawassa": [("Wolaita Sodo", 4), ("Dilla", 3)],
    "Dilla": [("Hawassa", 3), ("Bule Hora", 4)],
    "Bule Hora": [("Dilla", 4), ("Yabello", 3)],
    "Yabello": [("Bule Hora", 3), ("Arba Minch", 4)],
    "Arba Minch": [("Yabello", 4)],

    "Assella": [("Adama", 4), ("Dodolla", 3)],
    "Dodolla": [("Assella", 3), ("Bale", 13)],
    "Bale": [("Dodolla", 13), ("Sof Oumer", 23), ("Liben", 11)],
    "Sof Oumer": [("Bale", 23), ("Goba", 6)],
    "Goba": [("Sof Oumer", 6)],
    "Liben": [("Bale", 11)]
}


def uniform_cost_search(graph, start, goal):
    priority_queue = [(0, start, [start])]
    visited = set()

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)
            for neighbor, edge_cost in graph.get(node, []):
                if neighbor not in visited:
                    heapq.heappush(
                        priority_queue,
                        (cost + edge_cost, neighbor, path + [neighbor])
                    )

    return None, float("inf")


def multi_goal_ucs(graph, start, goals):
    remaining_goals = set(goals)
    current = start
    full_path = [start]
    total_cost = 0

    while remaining_goals:
        best_goal = None
        best_cost = float("inf")
        best_path = None

        for goal in remaining_goals:
            path, cost = uniform_cost_search(graph, current, goal)
            if cost < best_cost:
                best_cost = cost
                best_goal = goal
                best_path = path

        total_cost += best_cost
        full_path.extend(best_path[1:])
        current = best_goal
        remaining_goals.remove(best_goal)

    return full_path, total_cost


if __name__ == "__main__":

    print("=== UCS: Addis Ababa to Lalibela ===")
    path, cost = uniform_cost_search(
        ethiopia_graph,
        "Addis Ababa",
        "Lalibela"
    )
    print("Path:", " → ".join(path))
    print("Cost:", cost)

    print("\n=== Multi-Goal UCS ===")
    goals = [
        "Axum", "Gondar", "Lalibela", "Babile",
        "Jimma", "Bale", "Sof Oumer", "Arba Minch"
    ]

    path, cost = multi_goal_ucs(
        ethiopia_graph,
        "Addis Ababa",
        goals
    )

    print("Visit Order:")
    print(" → ".join(path))
    print("Total Cost:", cost)
