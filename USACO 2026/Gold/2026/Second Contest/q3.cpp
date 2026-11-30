#include <bits/stdc++.h>
using namespace std;
 
int main() {
    ios_base::sync_with_stdio(0); cin.tie(0);
    int n, f;
    cin >> n >> f;
 
    vector<int> nxt(n + 1), hasFarmer(n + 1, 0);
    vector<vector<int>> radj(n + 1);
 
    for (int i = 1; i <= n; i++) {
        cin >> nxt[i];
        radj[nxt[i]].push_back(i);
    }
    for (int i = 1; i <= f; i++) {
        int s;
        cin >> s;
        hasFarmer[s] = 1;
    }
 
    vector<int> vis(n + 1, 0), close(n + 1, (int)1e9), ans(n + 1);
 
    for (int start = 1; start <= n; start++) {
        if (vis[start])
            continue;
        
        // Get cycle
        int cur = start;
        vector<int> cycle;
 
        while (vis[cur] != 2) {
            if (++vis[cur] == 2)
                cycle.push_back(cur);
            cur = nxt[cur];
        }
 
        // Get tree info
        int csz = cycle.size();
        vector<int> good(csz, 1), chop(csz, 1e9);
        vector<pair<int, int>> relevant;
 
        for (int i = 0; i < csz; i++) {
            function<void(int, int)> dfs = [&](int cur, int d){
                int pos = (i - d % csz + csz) % csz;
                vis[cur] = 1;
                relevant.push_back({cur, pos});
 
                if (hasFarmer[cur]) {
                    good[pos] = 0;
                    close[cur] = 0;
                }
                for (int to : radj[cur]) {
                    if (cur == cycle[i] && to == cycle[(i - 1 + csz) % csz])
                        continue;
                    dfs(to, d + 1);
                    close[cur] = min(close[cur], close[to] + 1);
                }
            };
            dfs(cycle[i], 0);
        }
        // Get distances to nearest good waiting spot
        for (int i = 2 * csz - 1; i >= 0; i--) 
            chop[i % csz] = good[i % csz] ? 0 : chop[(i + 1) % csz] + 1;
        
        // Adjust close for cycle nodes
        for (int i = 0; i < 2 * csz - 1; i++)
            close[cycle[i % csz]] = min(close[cycle[i % csz]], close[cycle[(i - 1 + csz) % csz]] + 1);
 
        // Solve for each node
        for (auto [cur, st] : relevant) {
            if (close[cur] >= (int)1e8) {
                ans[cur] = -2;
                continue;
            }
 
            int ret = close[cur] - 1 - chop[(st - close[cur] % csz + 1 + csz) % csz];
            ans[cur] = ret >= 0 ? ret : -1;
        }
    }
    for (int i = 1; i <= n; i++)
        cout << ans[i] << "\n";
}