using namespace std;
#include <iostream>
#include <vector>
#include <algorithm>
#include <map>
 
#define MAXN 200005
 
int N, Q, a[MAXN], f[MAXN];
long long c[MAXN], dp[MAXN][3], ans[MAXN];
 
vector<int> pos;
map<int, vector<int>> nodes, qs;
 
long long med(int x, int y, int z) {
	return x ^ y ^ z ^ min({x, y, z}) ^ max({x, y, z});
}

void merge(int p) {
    long long cost[3] = {c[p], c[p], c[p]};
    cost[f[p]] = 0;
    if(2 * p + 1 >= N) {
        for(int i = 0;i < 3;++i) dp[p][i] = cost[i];
        return;
    }

    int l = 2 * p + 1;
    int r = 2 * p + 2;

    dp[p][0] = dp[p][1] = dp[p][2] = 1e15;

    for(int i = 0; i < 3; ++i) {
        for(int j = 0; j < 3; ++j) {
            for(int k = 0; k < 3; ++k) {
                dp[p][med(i, j, k)] = min(dp[p][med(i, j, k)], cost[i] + dp[l][j] + dp[r][k]);
            }
        }
    }
    return;
}

void update(int p, int state) {
    f[p] = state;
    while(true) {
        merge(p);
        if(!p) break;
        p = (p - 1) / 2;
    }
    return;
}

int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);

    cin >> N;
    for(int i = 0;i < N;++i) {
        cin >> a[i] >> c[i];
        nodes[a[i]].push_back(i);
        pos.push_back(a[i]);
    }

    cin >> Q;
    for(int i = 0;i < Q;++i) {
        int uwu;
        cin >> uwu;
        qs[uwu].push_back(i);
        pos.push_back(uwu);
    }

    sort(pos.begin(), pos.end());
    pos.resize(unique(pos.begin(), pos.end()) - pos.begin());

    for(int i = N - 1;i >= 0;--i)
    merge(i);

    for(int uwu : pos) {
        // to update all states to equality first
        reverse(nodes[uwu].begin(), nodes[uwu].end());
        for(auto owo : nodes[uwu]) {
            update(owo, 1);
        }

        // Answer the queries
        for(auto xwx : qs[uwu]) {
            ans[xwx] = dp[0][1];
        }

        // Update all the states to greater than
        for(auto owo : nodes[uwu]) {
            update(owo, 2);
        }
    }

    for(int i = 0;i < Q;++i) {
        cout << ans[i] << endl;
    }

    return 0;
}