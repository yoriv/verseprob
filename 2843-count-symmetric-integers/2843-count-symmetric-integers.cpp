class Solution {
public:
    int countSymmetricIntegers(int low, int high) {
        int count = 0;
        
        for (int i = low; i <= high; ++i) {
            std::string s = std::to_string(i);
            int len = s.length();
            
            if (len % 2 != 0) {
                continue;
            }
            
            int n = len / 2;
            int left_sum = 0;
            int right_sum = 0;
            
            for (int j = 0; j < n; ++j) {
                left_sum += s[j] - '0';
            }
            
            for (int j = n; j < len; ++j) {
                right_sum += s[j] - '0';
            }
            
            if (left_sum == right_sum) {
                count++;
            }
        }
        
        return count;
    }
};