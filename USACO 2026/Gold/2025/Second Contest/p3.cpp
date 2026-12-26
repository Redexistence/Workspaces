#include <algorithm>
#include <cstdio>
 
const int INF = 1e9 + 7;
 
int adj[16][16];
 
int dp[1 << 16];
int N, M;
 
int flip[1 << 16];  // change to cost if subset is flipped
 
int main() {
	scanf("%d %d", &N, &M);
	for (int i = 0; i < M; i++) {
		int U, V;
		scanf("%d %d", &U, &V);
		U--, V--;
		adj[U][V] = adj[V][U] = 1;
	}
	for (int mask = 0; mask < (1 << N); mask++) {
		for (int i = 0; i < N; i++) {
			for (int j = i + 1; j < N; j++) {
				if ((mask & (1 << i)) && (mask & (1 << j))) {
					if (adj[i][j]) {
						flip[mask]++;
					} else {
						flip[mask]--;
					}
				}
			}
		}
	}
	dp[0] = N * (N - 1) / 2 - M;
	for (int mask = 1; mask < (1 << N); mask++) {
		dp[mask] = INF;
		for (int sub = mask; sub; sub = (sub - 1) & mask) {
			dp[mask] = std::min(dp[mask], dp[mask & ~sub] + flip[sub]);
		}
	}
	printf("%d\n", dp[(1 << N) - 1]);
}