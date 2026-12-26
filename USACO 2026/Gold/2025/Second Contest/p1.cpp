#include<bits/stdc++.h>
using namespace std;

using ll = long long;
template<class T> using V = vector<T>;

int root;
V<int> vis;
V<int> A;
V<ll> C;
V<V<int>> child;
ll tot = 0;

array<ll, 2> dp(int x) {
    vis.push_back(x);
    array<ll, 2> ret{0, C[x]};
    for (int c : child[x]) {
        if (c == root) continue;
        auto cret = dp(c);
        ret[0] += cret[1];
        ret[1] += min(cret[0], cret[1]);
    }
    return ret;
}

pair<ll, V<int>> solve_rooted(int r) {
    vis = {};
    root = r;
    ll ans = dp(r)[1];
    return {ans, vis};
}

void solve_cycle(int r, V<bool> &done) {
    auto [ans1, vis1] = solve_rooted(r);
    auto [ans2, vis2] = solve_rooted(A[r]);
    tot += min(ans1, ans2);
    for (int i : vis1) done[i] = true;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    A.resize(N);
    C.resize(N);
    for (auto &x : A) cin >> x;
    for (auto &x : C) cin >> x;

    child = V<V<int>>(N);
    for (int i = 0; i < N; i++) {
        A[i]--;
        child[A[i]].push_back(i);
        if (A[i] == i) C[i] = 0;
    }

    V<bool> done(N, false);

    for (int i = 0; i < N; i++) {
        if (!done[i]) {
            int x = i, y = A[i];
            while (x != y) {
                x = A[x];
                y = A[A[y]];
            }
            solve_cycle(x, done);
        }
    }

    cout << tot << endl;
}