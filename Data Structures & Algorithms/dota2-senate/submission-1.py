class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        count_r,count_d = 0,0
        i = 0
        senate = list(senate)

        while i < len(senate):
            if senate[i] == 'R':
                if count_d == 0:
                    count_r+=1
                else:
                    senate.append('D')
                    count_d-=1
            else:
                if count_r == 0:
                    count_d+=1
                else:
                    senate.append('R')
                    count_r -=1
            
            i+=1
        
        return "Radiant" if count_r > count_d else "Dire"