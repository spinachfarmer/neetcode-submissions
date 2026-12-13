class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
            input: list of intergers and target sum
            output: return index of numbers that ads up to target sum with smaller first

            ex. nums = [3,5,4,6], target = 7
             iterate nums
                see 3 want to find 7-3 = 4 
                search dict for 4 nothign there
                can store into dict {3:0}
                
                on 5 will add {5:1}

                on 4 will search dict dict for 3 see position return right away

        '''
        temp = dict()

        for i, num in enumerate(nums):
            if target-num not in temp:
                temp[num] = i
            else:
                return [temp[target-num],i]
            
        