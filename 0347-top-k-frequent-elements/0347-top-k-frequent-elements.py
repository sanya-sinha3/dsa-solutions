class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        
        groups = {}
        for num, freq in count.items():
            if freq not in groups:
                groups[freq] = []
            groups[freq].append(num)

        # Badi frequency se chhoti ki taraf
        result = []
        for freq in range(len(nums), 0, -1):
            for num in groups.get(freq, []):
                result.append(num)
                if len(result) == k:
                    return result