class Solution {
    public int[] twoSum(int[] nums, int target) {
        int n=nums.length;
        HashMap<Integer,Integer> seen=new HashMap<>();
        for(int i=0;i<n;i++){
            int rem=target-nums[i];
            if(seen.containsKey(rem)){
                return new int[]{seen.get(rem),i};
            }
            seen.put(nums[i],i);
        }
        return new int[]{-1,-1};
    }
}