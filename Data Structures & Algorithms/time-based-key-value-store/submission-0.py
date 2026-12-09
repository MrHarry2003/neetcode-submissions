class TimeMap:

    def __init__(self):
        self.storage: defaultdict[str, list[tuple[int, str]]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.storage[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if(len(self.storage[key]) == 0): return ""

        valueList = self.storage[key]
        listLen = len(valueList)
        lowestValue = valueList[0][0]

        if(timestamp < lowestValue): return ""
        start, end = 0, listLen-1
        last_small_value = 0

        while(start <= end):
            mid = start + (end-start)//2
            mid_value = valueList[mid][0]

            if(mid_value == timestamp): 
                return valueList[mid][1]
            elif(mid_value < timestamp): 
                start = mid + 1
                last_small_value = mid
            else: 
                end = mid -1
        
        return valueList[last_small_value][1]