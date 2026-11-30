class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        i,j = 0,0
        diff = 0
        arr1 = sentence1.split(" ")
        arr2 = sentence2.split(" ")
        print(arr1)
        if len(arr1)>len(arr2)+ 1 or len(arr2)>len(arr1)+1:
            return False
        while i<len(arr1) and j <len(arr2):
            print("check ",arr1[i]== arr2[j])
            if arr1[i]== arr2[j]:
                i+=1
                j+=1
            else:
                if len(arr1)>len(arr2):
                    diff+=1
                    i+=1
                elif len(arr2)>len(arr1):
                    diff+=1
                    j+=1
                else:
                    return False
        print(diff)
        return True if diff ==1 else False
