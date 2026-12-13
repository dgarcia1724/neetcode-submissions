class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        visited = set(deadends)

        if "0000" in visited:
            return -1
        
        q = collections.deque([("0000", 0)])
        visited.add("0000")

        def neighbors(lock):
            res = []
            for i in range(4):
                digit = str(  (int(lock[i])+1)%10   )
                res.append(lock[:i] + digit + lock[i+1:])
                
                
                digit = str(  (int(lock[i])-1+10)%10   )
                res.append(lock[:i] + digit + lock[i+1:])


            return res




        while q:
            lock, turns = q.popleft()

            if lock == target:
                return turns
            
            for nei in neighbors(lock):
                if nei not in visited:
                    visited.add(nei)
                    q.append((nei, turns + 1))
            
        
        return -1 
            

            


        