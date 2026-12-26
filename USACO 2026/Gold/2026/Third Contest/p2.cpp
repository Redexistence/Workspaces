#include <bits/stdc++.h>
using namespace std;
#define int int64_t
using vi = vector<int>;
#define FOR(i, a, b) for (int i = (a); i < (b); i++)
#define all(x) x.begin(), x.end()
#define nl '\n'

void solve() {
    int n, m, k, l; cin >> n >> m >> k >> l;
    vector<int> s(k); for (auto& i : s) cin >> i;
    vector<int> d(l); for (auto& i : d) cin >> i;
    vector<vi> g(n + 1);
    FOR(_, 0, m) {
        int u, v; cin >> u >> v;
        g[u].push_back(v); g[v].push_back(u);
    }
    vi layer[n];
    queue<int> q; q.push(1);
    vi dist(n + 1, -1); dist[1] = 0;
    while (q.size()) {
        int u = q.front(); q.pop();
        layer[dist[u]].push_back(u);
        for (int v : g[u]) if (dist[v] == -1) {
            dist[v] = dist[u] + 1;
            q.push(v);
        }
    }
    vi flower(n);
    int mx = 0;
    for (int i : s) {
        mx = max(mx, dist[i]);
        if (flower[dist[i]]) {
            cout << string(n - 1, '0') << nl;
            return;
        }
        flower[dist[i]] = i;
    }
    vi dp(n + 1);
    for (int i : d) {
        if (dist[i] > mx) dp[i] = 1;
        if (dist[i] == mx and flower[dist[i]]) dp[i] = 1;
    }
    for (int l = n - 2; l >= 0; l--) {
        for (int i : layer[l]) for (int j : g[i])
            if (flower[l + 1]) {
                if (j == flower[l + 1]) dp[i] |= dp[j];
            } else {
                if (dist[i] + 1 == dist[j]) dp[i] |= dp[j];
            }
    }
    vi dp2(n + 1);
    dp2[1] = 1;
    FOR(l, 0, n - 1) {
        for (int i : layer[l]) for (int j : g[i])
            if (flower[l + 1]) {
                if (j == flower[l + 1]) dp2[j] |= dp2[i];
            } else {
                if (dist[i] + 1 == dist[j]) dp2[j] |= dp2[i];
            }
    }
    FOR(i, 2, n + 1) cout << "01"[dp[i] and dp2[i]];
    cout << nl;
}

signed main() {
    ios::sync_with_stdio(0); cin.tie(0);
    int t; cin >> t; while (t--) solve();
}