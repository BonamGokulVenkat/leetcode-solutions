class Solution {
    public int maxProfit(int[] prices) {
        int minBrought=Integer.MAX_VALUE;
        int ans=0;
        for(int i=0;i<prices.length;i++){
            ans=Math.max(ans,prices[i]-minBrought);
            minBrought=Math.min(minBrought,prices[i]);
        }
        return ans;
    }
}