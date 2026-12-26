#include <bits/stdc++.h>
using namespace std;

using ll = long long;

constexpr int MOD = 1e9 + 7;

int modpow(int base, int exp) {
    int res = 1;
    for (; exp; exp /= 2, base = (1ll * base * base) % MOD) {
        if (exp & 1) { res = (1ll * res * base) % MOD; }
    }
    return res;
}

int main() {
    int n, m, q;
    cin >> n >> m >> q;
    vector<int> vals = {0, INT_MAX};
    vector<array<int, 2>> upds(m);
    for (auto &[l, r] : upds) {
        cin >> l >> r;
        r++;
        vals.push_back(l);
        vals.push_back(r);
    }

    // coordinate compression of all the relevant values
    sort(begin(vals), end(vals));
    vals.erase(unique(begin(vals), end(vals)), end(vals));

    // return here the coordinate compressed value of x
    const auto id = [&](int x) -> int {
        return lower_bound(begin(vals), end(vals), x) - begin(vals);
    };

    const int range_len = vals.size();
    vector<int> diff(range_len);
    for (const auto &[l, r] : upds) {
        diff[id(l)]++;
        diff[id(r)]--;
    }

    // pref[i] is the number of "1"s in the 1st i intervals
    vector<int> pref(range_len);
    for (int i = 0; i + 1 < range_len; i++) {
        diff[i + 1] += diff[i];
        diff[i] &= 1;
        pref[i + 1] = pref[i] + diff[i] * (vals[i + 1] - vals[i]);
    }

    // start hashing. hash the value of the array's first i intervals
    vector<int> pref_hash(range_len);
    for (int i = 0; i + 1 < range_len; i++) {
        const int len = vals[i + 1] - vals[i];
        const int pw2 = modpow(2, len);
        pref_hash[i + 1] =
            diff[i] * (pw2 - 1 + MOD) % MOD + (1ll * pref_hash[i] * pw2) % MOD;
        pref_hash[i + 1] %= MOD;
    }

    // now we can finally return the value of the range [l, r]
    const auto range_hash = [&](int l, int r) -> int {
        const auto get_pref = [&](int x) -> int {
            // we can prefix hash here, but there is possible that x might be in middle
            // split answer into the prefix hash and and a smaller interval
            const int pos = upper_bound(begin(vals), end(vals), x) - begin(vals) - 1;
            const int pw2 = modpow(2, x - vals[pos] + 1);
            return (1ll * pref_hash[pos] * pw2 + diff[pos] * (pw2 - 1)) % MOD;
        };

        // to get range hash from prefix hash.
        // need to offset prefix hash of [0, l - 1] so subtracting it works
        ll raw = get_pref(r) - 1ll * modpow(2, r - l + 1) * get_pref(l - 1);
        return (raw % MOD + MOD) % MOD;
    };

    // return number of 1s in the range
    const auto get_ones = [&](int l, int r) -> int {
        const auto get_pref = [&](int x) -> int {
            // again! we can use the prefix sum, but x might be in the middle
            // split answer into prefix sum value and a smaller interval
            const int pos = upper_bound(begin(vals), end(vals), x) - begin(vals);
            return pref[pos - 1] + diff[pos - 1] * (x - vals[pos - 1] + 1);
        };

        return get_pref(r) - get_pref(l - 1);
    };

    for (int t = 0; t < q; t++) {
        int l, r, k;
        cin >> l >> r >> k;
        const int num_ones  = get_ones(l, r);
        if (num_ones >= k) {
            cout << modpow(2, k) - 1 << "\n";
        } else {
            // conduct binary search to find smallest suffix with k - num_ones 0s
            int lo = l, hi = r;
            while (lo < hi) {
                int mid = (lo + hi + 1) / 2;
                bool works  = (r - mid + 1) - get_ones(mid, r) >= k - num_ones;
                works ? lo = mid : hi = mid - 1; 
            }

            const int suffix_hash = range_hash(lo, r);
            const int suffix_ones = get_ones(lo, r);
            const ll res=
                suffix_hash + modpow(2, k) - modpow(2, k - (num_ones - suffix_ones));
            cout << (res % MOD + MOD) % MOD << "\n";
        }
    }
}