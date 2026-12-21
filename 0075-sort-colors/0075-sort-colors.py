class Solution:
    def sortColors(self, arr: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        index = 0
        for i in range(len(arr)):
            if(arr[i] == 0):
                arr[i],arr[index] = arr[index],arr[i]
                index+=1
        index = len(arr) - 1

        for i in range(len(arr) - 1, -1, -1):
            if(arr[i] == 2):
                arr[i],arr[index] =arr[index],arr[i]
                index-=1
                