import json

class View:
    def __init__(self, directory="."):
        self.directory = directory

    def save_universe(self, universe):
        filename = f"{self.directory}/{universe.name.lower()}.json"
        with open(filename, "w") as f:
            json.dump(universe.to_dict(), f, indent=2)
        print(f"Saved {universe.name} -> {filename}")
