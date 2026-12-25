class Solution {
    public boolean isPalindrome(String s) {
        s=s.toLowerCase();
        StringBuilder sb=new StringBuilder();
        int n=s.length();
        for(char ch:s.toCharArray()){
            if(('a'<=ch && ch<='z')||('0'<=ch && ch<='9')){
                sb.append(ch);
            }
        }
        s=sb.toString();
        int i=0;
        int j=s.length()-1;
        while(i<j){
            if(s.charAt(i)!=s.charAt(j)){
                return false;
            }
            i++;
            j--;
        }
        return true;
    }
}