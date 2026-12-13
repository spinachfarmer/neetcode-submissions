class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
            input: list of str
            output: group into all have same characters 

            ex. strs = ["act","pots","tops","cat","stop","hat"]
                frequency map?

                act, 1 a, 1 c, 1 t
                pots, 1 p, 1 o, 1 t, 1 s

                iterate strs
                    act see which rest of the words have a 
                
                wait make another str but sort all the words 
                dict {sorted(word) : word}
                
        '''

        temp = dict()

        for word in strs:
            key = "".join(sorted(word))
            if key not in temp:
                temp[key] = [word]
            else:
                temp[key].append(word)

        return list(temp.values())

