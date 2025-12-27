from collections import deque

ethiopia_graph = {

    "Kartum": ["Humera", "Metema"],
    "Humera": ["Kartum", "Shire", "Debarke"],
    "Shire": ["Humera", "Axum", "Debarke"],
    "Axum": ["Shire", "Adwa"],
    "Adwa": ["Axum", "Adigrat", "Mekelle"],
    "Adigrat": ["Adwa", "Asmara", "Mekelle"],
    "Asmara": ["Adigrat"],
    "Debarke": ["Humera", "Shire", "Gondar"],
    "Metema": ["Kartum", "Gondar"],
    "Gondar": ["Debarke", "Metema", "Azezo"],
    "Azezo": ["Gondar", "Bahir Dar"],
    "Bahir Dar": ["Azezo", "Debre Tabor", "Metekel", "Injibara"],
    "Debre Tabor": ["Bahir Dar", "Lalibela"],
    "Lalibela": ["Debre Tabor", "Woldia"],
    "Metekel": ["Bahir Dar"],
    "Injibara": ["Bahir Dar", "Finote Selam"],
    "Finote Selam": ["Injibara", "Debre Markos"],
    "Debre Markos": ["Finote Selam", "Debre Sina"],

    "Debre Sina": ["Debre Markos", "Kemise", "Debre Birhan"],
    "Debre Birhan": ["Debre Sina", "Addis Ababa"],
    "Kemise": ["Debre Sina", "Dessie"],
    "Dessie": ["Kemise", "Woldia"],
    "Woldia": ["Dessie", "Lalibela", "Samara"],
    "Samara": ["Woldia", "Gabi Rasu", "Fanti Rasu"],
    "Gabi Rasu": ["Samara", "Awash"],
    "Fanti Rasu": ["Samara", "Kilbet Rasu"],
    "Kilbet Rasu": ["Fanti Rasu"],

    "Addis Ababa": ["Debre Birhan", "Ambo", "Adama"],
    "Ambo": ["Addis Ababa", "Nekemte", "Wolkite"],
    "Nekemte": ["Ambo", "Gimbi"],
    "Gimbi": ["Nekemte", "Dembi Dollo"],
    "Dembi Dollo": ["Gimbi", "Assosa", "Gambela"],
    "Assosa": ["Dembi Dollo"],
    "Gambela": ["Dembi Dollo"],

    "Wolkite": ["Ambo", "Jimma"],
    "Jimma": ["Wolkite", "Bonga"],
    "Bonga": ["Jimma", "Tepi", "Dawro"],
    "Tepi": ["Bonga", "Gore"],
    "Gore": ["Tepi", "Bedelle"],
    "Bedelle": ["Gore", "Nekemte"],
    "Dawro": ["Bonga", "Wolaita Sodo"],
    "Wolaita Sodo": ["Dawro", "Hossana"],
    "Hossana": ["Wolaita Sodo", "Shashemene"],

    "Shashemene": ["Hossana", "Hawassa", "Dodolla"],
    "Hawassa": ["Shashemene", "Dilla"],
    "Dilla": ["Hawassa", "Bule Hora"],
    "Bule Hora": ["Dilla", "Yabello"],
    "Yabello": ["Bule Hora", "Moyale"],
    "Moyale": ["Yabello", "Nairobi"],
    "Nairobi": ["Moyale"],

    "Adama": ["Addis Ababa", "Matahara", "Assella"],
    "Matahara": ["Adama", "Awash"],
    "Awash": ["Matahara", "Chiro", "Gabi Rasu"],
    "Chiro": ["Awash", "Dire Dawa"],
    "Dire Dawa": ["Chiro", "Harar"],
    "Harar": ["Dire Dawa", "Babile"],
    "Babile": ["Harar", "Jigjiga"],
    "Jigjiga": ["Babile", "Dega Habur"],
    "Dega Habur": ["Jigjiga", "Kebri Dehar"],
    "Kebri Dehar": ["Dega Habur", "Gode"],
    "Gode": ["Kebri Dehar", "Dollo"],
    "Dollo": ["Gode", "Mogadishu"],
    "Mogadishu": ["Dollo"],

    "Assella": ["Adama", "Dodolla"],
    "Dodolla": ["Assella", "Bale"],
    "Bale": ["Dodolla", "Sof Oumer", "Liben"],
    "Sof Oumer": ["Bale", "Goba"],
    "Goba": ["Sof Oumer"],
    "Liben": ["Bale"]
}



class TravelingEthiopiaSearch:
    def __init__(self, graph, start, goal, strategy):
        self.graph = graph
        self.start = start
        self.goal = goal
        self.strategy = strategy.lower()

    def solve(self):
        if self.strategy == "bfs":
            return self.bfs()
        elif self.strategy == "dfs":
            return self.dfs()
        else:
            raise ValueError("Strategy must be bfs or dfs")

    def bfs(self):
        queue = deque([[self.start]])
        visited = set()

        while queue:
            path = queue.popleft()
            city = path[-1]

            if city == self.goal:
                return path

            if city not in visited:
                visited.add(city)
                for neighbor in self.graph.get(city, []):
                    queue.append(path + [neighbor])

        return None

    def dfs(self):
        stack = [[self.start]]
        visited = set()

        while stack:
            path = stack.pop()
            city = path[-1]

            if city == self.goal:
                return path

            if city not in visited:
                visited.add(city)
                for neighbor in reversed(self.graph.get(city, [])):
                    stack.append(path + [neighbor])

        return None


#---------run----------
if __name__ == "__main__":
    search_bfs = TravelingEthiopiaSearch(
        ethiopia_graph,
        start="Addis Ababa",
        goal="Gondar",
        strategy="bfs"
    )
    print("BFS Path:", search_bfs.solve())

    search_dfs = TravelingEthiopiaSearch(
        ethiopia_graph,
        start="Addis Ababa",
        goal="Gondar",
        strategy="dfs"
    )
    print("DFS Path:", search_dfs.solve())
