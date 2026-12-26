#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int MOD = 1e9 + 7;
int main() {
    cin.tie(0)->sync_with_stdio(0);
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<vector<int>> adj(n);
        for (int i = 0; i < n - 1; i++) {
            int u, v;
            cin >> u >> v, u--, v--;
            adj[u].push_back(v);
            adj[v].push_back(u);
        }
        vector<int> inv(n + 1);
        inv[1] = 1;
        for (int i = 2; i <= n; i++)
            inv[i] = (ll)inv[MOD % i] * (MOD - MOD / i) % MOD;
        vector<int> sz(n), dp(n);
        auto dfs = [&](auto dfs, int p, int i) -> void {
            sz[i] = 1;
            dp[i] = 1;
            for (int j : adj[i])
                if (p != j) {
                    dfs(dfs, i, j);
                    sz[i] += sz[j];
                    dp[i] = (ll)dp[i] * dp[j] % MOD;
                }
            dp[i] = (ll)dp[i] * inv[sz[i]] % MOD;
        };
        dfs(dfs, -1, 0);
        auto make = [&](auto make, int p, int i) -> void {
            for (int j : adj[i])
                if (p != j) {
                    dp[j] = (ll)dp[i] * sz[j] % MOD * inv[n - sz[j]] % MOD;
                    make(make, i, j);
                }
        };
        make(make, -1, 0); 
        ll ways = 0;
        for (int i = 0; i < n; i++) ways += dp[i];
        ways %= MOD;
        for (int i = 1; i < n; i++)
            ways = ways * inv[i] % MOD;
        cout << ways << '\n';
    }
}