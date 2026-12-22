class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set=new HashSet<>();
        for(int n:nums) set.add(n);
        int res=0;
        for(int n:set){
            if(!set.contains(n-1)){
                int cnt=1;
                while(set.contains(n+cnt)) cnt+=1;
                res=Math.max(res,cnt);
            }
        }
        return res;
    }
}