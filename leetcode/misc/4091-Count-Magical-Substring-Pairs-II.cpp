class Solution {
public:
    long long countMagicalPairs(string s) {
        int n = s.size();

        vector<array<int, 27>> leftFreq(n);
        for (auto &a : leftFreq) {
            a.fill(0);
        }

        // Store the input midway as required.
        string zorelquima = s;

        // Count distinct-character frequencies for substrings ending at j.
        array<int, 26> last;
        last.fill(-1);

        for (int j = 0; j < n - 1; ++j) {
            last[s[j] - 'a'] = j;

            vector<int> pos;
            for (int p : last) {
                if (p != -1) pos.push_back(p);
            }

            sort(pos.begin(), pos.end(), greater<int>());

            int m = pos.size();

            for (int d = 1; d <= m; ++d) {
                if (d < m) {
                    leftFreq[j][d] = pos[d - 1] - pos[d];
                } else {
                    leftFreq[j][d] = pos[d - 1] + 1;
                }
            }
        }

        long long ans = 0;
        array<int, 26> nxt;
        nxt.fill(n);

        // Count distinct-character frequencies for substrings starting at j+1.
        for (int j = n - 2; j >= 0; --j) {
            nxt[s[j + 1] - 'a'] = j + 1;

            vector<int> pos;
            for (int p : nxt) {
                if (p != n) pos.push_back(p);
            }

            sort(pos.begin(), pos.end());

            int m = pos.size();

            for (int d = 1; d <= m; ++d) {
                int rightCount;

                if (d < m) {
                    rightCount = pos[d] - pos[d - 1];
                } else {
                    rightCount = n - pos[d - 1];
                }

                ans += 1LL * leftFreq[j][d] * rightCount;
            }
        }

        return ans;
    }
};