class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count0 = 0
        prod = 1
        for num in nums:
            if not num:
                count0+=1
            else:
                prod *= num
        
        res = []
        if count0 ==0:
            for num in nums:
                res.append(prod//num)
        elif count0==1:
            for num in nums:
                if num:
                    res.append(0)
                else:
                    res.append(prod)
        else:
            res = [0 for num in nums]

        return res