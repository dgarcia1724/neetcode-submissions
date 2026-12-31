class FreqStack:

    def __init__(self):
        self.maxFreq = 0
        self.freqMap = collections.defaultdict(int)
        self.groupMap = collections.defaultdict(list)
        

    def push(self, val: int) -> None:
        # push val onto freqMap & get freq, 
        self.freqMap[val] += 1
        freq =  self.freqMap[val]

        # check if freq greater than max 
        self.maxFreq = max(freq, self.maxFreq)

        # add to groupMap
        self.groupMap[freq].append(val)
        

    def pop(self) -> int:
        # get rid of rightmost value from group 
        val = self.groupMap[self.maxFreq].pop()

        # decrement the freq for value we just popped 
        self.freqMap[val] -= 1
         
        # if top of stack is empty, decrement maxFreq
        if not self.groupMap[self.maxFreq]:
            self.maxFreq -= 1
        return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()