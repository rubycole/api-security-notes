class OldAPI:
    def fetch_data(self): return {"data": 1}
class NewAPI:
    def __init__(self, old): self.old = old
    def get(self): return self.old.fetch_data()["data"]
