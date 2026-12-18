class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #Input: strs = ["act","pots","tops","cat","stop","hat"]

        #[1,0,..,1,...,1,..., 0] => signature of anagram : "act" => "cat" => "tac" etc
        res = defaultdict(list)
        
        for word in strs:

            count = [0] * 26

            for ch in word:
                count[ord(ch) - ord("a")] += 1
            
            res[tuple(count)].append(word)
        
        return list(res.values())

