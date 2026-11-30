#include <cstdint>
#include <algorithm>
#include <array>
#include <iomanip>
#include <iostream>
#include <vector>

using namespace std;

void solve() {
    int n;
    int64_t k;
    cin >> n >> k;
    vector<int64_t> a(n), b(n);
    for(auto& x: a) cin >> x;
    for(auto& x: b) cin >> x;
    auto can = [&](int64_t thresh) -> bool {
        vector<int64_t> na = a, nb = b;
        int64_t have = k;
        for (int i = 0; i < n; i++) {
            if(na[i] - nb[i] > thresh) {
                int64_t use = (na[i] - nb[i] - thresh + 1) / 2;
                if(use > have) return false;
                na[i] -= use;
                nb[i] += use;
                have -= use;
            }
        }
        if(have < 0) return false;
        int64_t lhs = *min_element(nb.begin(), nb.end());
        int64_t abound = lhs + thresh;
        __int128_t need = 0;
        vector<int64_t> xincs;
        int64_t lastx = lhs;
        int64_t inc = 0;
        for(int i = 0; i < n; i++) {
            xincs.push_back(nb[i]);
            if(na[i] > abound) {
                need += na[i] - abound;
                inc--;
                xincs.push_back(na[i]-thresh);
            }
        }
        if(need <= have) return true;
        sort(xincs.begin(), xincs.end());
        for(int i = 0; i < xincs.size() && inc < 0; i++) {
            auto currx = xincs[i];
            need += (currx - lastx) * __int128_t(inc);
            if(need <= have) return true;
            inc++;
            lastx = currx;
        }
        return false;
    };
    int64_t lhs = -2.1e18;
    int64_t rhs = 2.1e18;
    while(lhs < rhs) {
        int64_t mid = lhs + (rhs - lhs) / 2;
        if(can(mid)) rhs = mid;
        else lhs = mid + 1;
    }
    cout << lhs << "\n";
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t;
    cin >> t;
    while(t--) solve();
}