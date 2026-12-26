#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using pi = pair<int, int>;
using ppi = pair<pi, pi>;

ll sq(ll x) { return x * x; }

int sqrt_safe(ll x) {
    assert(x >= 0);
    int s = sqrt(x);
    while (!(sq(s + 1) > x)) ++s;
    while (sq(s) > x) --s;
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int N, T, X, Y;
    cin >> N >> T >> X >> Y;
    multiset<ppi> bad;
    multiset<ll> cands;

    auto make_range = [&](ll &ans, pi x_range, int &x) {
        assert(x_range.first <= x_range.second);
        if (x < x_range.first) {
            ans += x_range.first - x;
            x = x_range.first;
        }
        if (x > x_range.second) {
            ans += x - x_range.second;
            x = x_range.second;
        }
    };
    auto get_cost = [&](pair<pi, pi> l, pair<pi, pi> r) {
        pi x_range{l.first.second, r.first.first};
        pi y_range{l.second.second, r.second.first};
        int cx = X, cy = Y;
        ll ans = 0;
        make_range(ans, x_range, cx);
        make_range(ans, y_range, cy);
        ans += sqrt_safe(sq(cx) + sq(cy));
        return ans;
    };
    auto add_cost = [&](pair<pi, pi> l, pair<pi, pi> r, int sgn) {
        auto c = get_cost(l, r);
        if (sgn == 1) cands.insert(c);
        else {
            auto it = cands.find(c);
            assert(it != end(cands));
            cands.erase(it);
        }
    };
    auto isect = [&](ppi a, ppi b) {
        assert(a <= b);
        if (a.first.second <= b.first.first &&
            a.second.second <= b.second.first)
            return 0;
        return 1;
    };
    auto add = [&](auto it, int sgn) {
        bool has_prev = it != begin(bad);
        bool has_next = next(it) != end(bad);
        if (has_prev) add_cost(*prev(it), *it, sgn);
        if (has_next) add_cost(*it, *next(it), sgn);
        if (has_prev && has_next) add_cost(*prev(it), *next(it), -sgn);
    };
    auto merge_pair = [&](pi &a, pi b) {
        a.first = min(a.first, b.first);
        a.second = max(a.second, b.second);
    };
    auto merge_pairs = [&](ppi &a, ppi b) {
        merge_pair(a.first, b.first);
        merge_pair(a.second, b.second);
    };

    auto ins_line = [&](int x, int y) {
        ppi p{{x, x}, {y, y}};
        while (true) {
            auto it = bad.lower_bound(p);
            if (it != end(bad) && isect(p, *it)) {
                add(it, -1);
                merge_pairs(p, *it);
                bad.erase(it);
                continue;
            }
            if (it != begin(bad) && isect(*prev(it), p)) {
                auto IT = prev(it);
                add(IT, -1);
                merge_pairs(p, *IT);
                bad.erase(IT);
                continue;
            }
            break;
        }
        auto it = bad.insert(p);
        add(it, 1);
    };
    for (int x : {0, (int)1e9}) ins_line(x, x);
    vector<vector<pi>> upds(T);
    for (int i = 0; i < N; i++) {
        int s, x, y;
        cin >> s >> x >> y;
        upds.at(s).push_back({x, y});
    }
    for (int i = 0; i < T; i++) {
        for (auto [x, y] : upds.at(i)) ins_line(x, y);
        cout << *begin(cands) << '\n';
    }
}