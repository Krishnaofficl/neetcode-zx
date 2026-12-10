class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        
        int l = 0;
        int currSum = 0;
        int n = nums.size();
        int res = INT_MAX;

        for(int r=0;r<n;r++){
            currSum += nums[r];
            while(currSum >= target){
                res = min(res, r-l+1);
                currSum -= nums[l++];
            }
        }
        return res!=INT_MAX ? res : 0;
    }
};