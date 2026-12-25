class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;
        int[] res = new int[26];
        char[] s1 = s.toCharArray();
        for(char ch : s1){
            res[ch-'a']++;
        }
        char[] s2 = t.toCharArray();
        for(char ch : s2){
           res[ch-'a']--;
        }
        for(int i : res){
            if(i!=0){
                return false;
            }
        }
        return true;
    }
}
