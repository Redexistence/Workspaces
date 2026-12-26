#include <bits/stdc++.h>
using namespace std;

void solve() {
    int n;
    cin >> n;
    vector<int> p(n);
    for (auto &i : p)
        cin >> i;
    
    // solve here
    stack<int> s;
    vector<int> nl(n, -1);
    for (int j = 0; j < 2; j++) {
        for (int i = 0; i < n ; i++) {
            while (s.size() && p[i] >= p[s.top()])
                s.pop();
            if (j == 1 && s.size())
                nl[i] = s.top();
            s.push(i);
        }
    }
    while (s.size())
        s.pop();
    vector<int> nr(n, -1);
    for (int j = 0; j < 2; j++) {
        for (int i = n - 1; i >= 0; i--) {
            while (s.size() && p[i] <= p[s.top()])
                s.pop();
            if (j == 1 && s.size())
                nr[i] = s.top();
            s.push(i);
        }
    }

    vector<int> ps(2 * n + 1);
    for (int i = 0; i < n; i++) {
        int l = nl[i], r = nr[i];
        if (min(l, r) == -1)
            continue;
        if ((l < i) ^ (i < r) ^ (l < r)) {
            if (l < r)
                l += n;
            ps[r + 1]++;
            ps[l + 1]--;
        }
    }
    for (int i = 1; i <= 2 * n; i++)
        ps[i] += ps[i - 1];
    vector<int> ans;
    for (int i = 1; i <= n; i++) {
        if (max(ps[i], ps[i + n]) == 0)
            ans.push_back(n - i);
    }
    reverse(ans.begin(), ans.end());

    // answer here
    int m = size(ans);
    cout << m << '\n';
    for (int i = 0; i < m; i++)
        cout << ans[i] << " \n"[i == m - 1];
    if (m == 0)
        cout << "\n";
}

signed main() {
    cin.tie(0)->sync_with_stdio(0);
    int t = 1;
    cin >> t;
    while (t--)
        solve();
}