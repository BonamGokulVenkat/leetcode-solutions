class Solution {
    public int maxSubArray(int[] nums) {
        int currSum=nums[0];
        int ans=nums[0];
        for(int i=1;i<nums.length;i++){
            int num=nums[i];
            currSum=Math.max(currSum+num,num);
            ans=Math.max(currSum,ans);
        }
        return ans;

    }
}