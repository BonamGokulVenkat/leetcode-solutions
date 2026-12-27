class Solution {
    public int minCostClimbingStairs(int[] cost) {
        int n=cost.length;
        int[] dp=new int[n];
        Arrays.fill(dp,-1);
        dp[0]=cost[0];
        dp[1]=cost[1];
        return Math.min(help(n-1,cost,dp),help(n-2,cost,dp));
    }
    public int help(int n,int[] cost,int[] dp){
        if(n<2){
            return dp[n];
        }
        if(dp[n]!=-1){
            return dp[n];
        }
        dp[n]=cost[n]+Math.min(
            help(n-1,cost,dp),
            help(n-2,cost,dp)
        );
        return dp[n];
    }
}