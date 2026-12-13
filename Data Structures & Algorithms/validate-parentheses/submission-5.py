class Solution:
    def isValid(self, s: str) -> bool:
        """
        input : string only containing 6 elements
        output: true false based on if valid paring of elements

        queue : First in first out, use dequee to implement
        stack: Last in First out (stack of plates) uses list

        ex. Trace examples
            ([]), ([)] < matching ex
            store match into dict for easy acces
            iterate string
                use stack add seen openings
                when see closing pop top of stack + check matching
                if not match auto false
            if after iterating everything stil stuff in stack also  fail
        """
        stack = []
        pairs = {'(':')', '[':']', '{':'}'}

        for element in s:
            #for open
            if element in pairs: # how to just search the key?
                stack.append(element)
            # for close
            else:
                if not stack:
                    return False
                if pairs[stack.pop()] != element:
                    return False

        return not stack
            
