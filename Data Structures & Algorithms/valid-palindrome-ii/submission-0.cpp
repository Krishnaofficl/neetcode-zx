class Solution {
    bool isPal(const string& s, int l, int r){
        while(l<r){
            if(s[l]!=s[r]) return false;
            l++;
            r--;
        }
        return true;
    }
public:
    bool validPalindrome(string s) {
        int l=0;
        int r=s.length()-1;
        bool del = true;
        while(l<=r){
            if(s[l]==s[r]){
                l++;
                r--;
            }
            else{
                return isPal(s,l+1,r) || isPal(s,l,r-1);
            }
        }
        return true;
    }
};