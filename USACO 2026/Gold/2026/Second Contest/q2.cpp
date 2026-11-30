#include <bits/stdc++.h>
#define endl '\n'
#define f first
#define s second
using namespace std;

const int N = 2e5 + 5, A = 28;
int n, m;
vector<pair<int, int>> g[N];
int ans[N];

void ac() {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) ans[i] = -1, g[i].clear();
    for (int i = 1; i <= m; i++) {
        int a, b;
        char x;
        cin >> a >> b >> x;
        int c = (x - 'a'); //converts characters to integers
        g[a].push_back({c, b});
        g[b].push_back({c, a});
    }
    ans[1] = 0;
    vector<int> active;
    active.push_back(1);
    while (active.size()) {
        int min_edge = A;
        for (int i : active) { // finding min edge to take here
            for (auto j : g[i]) min_edge = min(min_edge, j.f);
        }
        vector<int> next_active;
        for (int i : active) {
            for (auto j : g[i]) {
                if (ans[j.s] == -1 && j.f == min_edge) {
                    ans[j.s] = ans[i] + 1;
                    next_active.push_back(j.s);
                }
            }
        }
        swap(next_active, active);
    }
    for (int i = 1; i <= n; i++) {
        if (i > 1) cout << " ";
        cout << ans[i];
    }
    cout << "\n";
}

int main() {
    int t;
    cin >> t;
    while (t--) ac();
}