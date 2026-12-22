class Solution {
    public int minDeletion(String s, int k) {
        int[] map=new int[26];
        for(char ch:s.toCharArray()){
            map[ch-'a']+=1;
        }
        Arrays.sort(map);
        int sum=0;
        for(int i=0;i<map.length-k;i++){
            sum+=map[i];
        }
        return sum;
    }
}