class TimeMap:

    def __init__(self):
        self.map = {} # key : [(value, time)]
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = []
        self.map[key].append((value,timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        if key not in self.map:
            return res
        options = self.map[key]
        l = 0
        r = len(options) - 1
        while l <= r:
            m = (l + r) // 2
            v, t = options[m]
            if t <= timestamp:
                res = v
                l = m + 1
            else:
                r = m - 1
        return res
        
