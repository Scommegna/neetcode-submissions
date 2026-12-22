class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        length = len(nums)

        if length == 0:
            return 0
            
        aux = sorted(nums)
        init = aux[0]
        greater = 1
        aux_counter = 1

        for item in aux:
            if item == init:
                continue

            if item == init + 1:
                aux_counter += 1
            else:
                if aux_counter > greater:
                    greater = aux_counter
                aux_counter = 1
            
            init = item

        if aux_counter > greater:
            greater = aux_counter

        return greater