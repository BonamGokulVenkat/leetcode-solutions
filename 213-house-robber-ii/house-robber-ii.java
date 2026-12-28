class Solution {
    public int rob(int[] nums) {
        int n=nums.length;
        if(n==0) return 0;
        if(n==1) return nums[0];
        return Math.max(solve(Arrays.copyOfRange(nums,0,n-1)),solve(Arrays.copyOfRange(nums,1,n)));
    }
    public int solve(int[] nums){
        int[] dp=new int[nums.length];
        Arrays.fill(dp,-1);
        return find(nums,nums.length-1,dp);
    }
    public int find(int[] nums,int i,int[] dp){
        if(i==0){
            return nums[0];
        }
        if(i==1){
            return Math.max(nums[0],nums[1]);
        }
        if(dp[i]!=-1){
            return dp[i];
        }
        dp[i]=Math.max(nums[i]+find(nums,i-2,dp),find(nums,i-1,dp));
        return dp[i];
    }
}