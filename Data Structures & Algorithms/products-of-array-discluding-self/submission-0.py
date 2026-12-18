class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        results = [1] * len(nums)

        # Pass 1: Store prefix products
        current = 1
        for i in range(len(nums)):
            results[i] = current
            current *= nums[i]

        # Pass 2: Multiply by suffix products
        current = 1
        for i in range(len(nums) - 1, -1, -1):
            results[i] *= current
            current *= nums[i]

        return results

    def productExceptSelf_loop(self, nums: List[int]) -> List[int]:
        output = []
        for i, _ in enumerate(nums):
            product = 1
            for j, num2 in enumerate(nums):
                if i != j:
                    product *= num2
            output.append(product)
        return output 
            
        