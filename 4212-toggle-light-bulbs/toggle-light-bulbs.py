class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hashmap = {}
        for bulb in bulbs :
            if bulb not in hashmap :
                hashmap[bulb] = 1
            else :
                hashmap[bulb] = 1 - hashmap[bulb] # toggles 1 -> 0 and 0 -> 1

        return sorted(bulb for bulb in hashmap if hashmap[bulb] == 1)