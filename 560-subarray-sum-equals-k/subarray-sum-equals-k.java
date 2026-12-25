class Solution {
    public int subarraySum(int[] nums, int k) {
        HashMap<Integer,Integer> prefix=new HashMap<>();
        prefix.put(0,1);
        int res=0;
        int sum=0;
        for(int num:nums){
            sum+=num;
            int diff=sum-k;
            res+=prefix.getOrDefault(diff,0);
            prefix.put(sum,prefix.getOrDefault(sum,0)+1);
        }
        return res;

    }
}