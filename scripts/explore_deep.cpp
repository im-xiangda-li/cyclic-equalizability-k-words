#include <bits/stdc++.h>
using namespace std;

struct Result {
    bool found = false;
    int N = -1, d2 = -1, d3 = -1;
    vector<int> P;
    string S;
    bool found_zero_ins = false;
    int N0 = -1;
    bool alg_without_uf = false;
    int alg_N = -1, alg_d2 = -1, alg_d3 = -1;
    vector<int> alg_P;
    bool coset_alg_without_uf = false;
    int calg_N = -1, calg_d2 = -1, calg_d3 = -1;
    vector<int> calg_P;
};

bool check_uf_and_alg(const vector<string>& ws, int N, const vector<int>& P, const vector<int>& d,
                      bool& alg_ok, bool& coset_ok, string& out_S, bool& zero_only) {
    int k = ws.size();
    int n = ws[0].size();
    // Determine alphabet
    set<char> alph;
    for (auto& w : ws) for (char c : w) alph.insert(c);

    // Check algebraic identity for every letter and every pair (r, s) with 1 <= r < s < k
    alg_ok = true;
    static int acc[256];
    int touched[256];
    for (char a : alph) {
        for (int r = 1; r < k && alg_ok; r++) {
            for (int s = r + 1; s < k && alg_ok; s++) {
                int tc = 0;
                for (int t = 0; t < n; t++) {
                    int p = P[t];
                    int drs = (ws[s][t] == a) - (ws[r][t] == a);
                    int d0s = (ws[s][t] == a) - (ws[0][t] == a);
                    int d0r = (ws[r][t] == a) - (ws[0][t] == a);
                    if (drs) { acc[p] += drs; touched[tc++] = p; }
                    if (d0s) { int q = p - d[r]; if (q < 0) q += N; acc[q] -= d0s; touched[tc++] = q; }
                    if (d0r) { int q = p - d[s]; if (q < 0) q += N; acc[q] += d0r; touched[tc++] = q; }
                }
                for (int i = 0; i < tc; i++) {
                    if (acc[touched[i]] != 0) alg_ok = false;
                    acc[touched[i]] = 0;
                }
            }
        }
    }
    if (!alg_ok) { coset_ok = false; return false; }

    // Check coset balance
    int g = N;
    for (int r = 1; r < k; r++) g = std::gcd(g, d[r]);
    coset_ok = true;
    for (char a : alph) {
        for (int r = 1; r < k && coset_ok; r++) {
            vector<int> csum(g, 0);
            for (int t = 0; t < n; t++) {
                csum[P[t] % g] += (ws[r][t] == a) - (ws[0][t] == a);
            }
            for (int c = 0; c < g; c++) if (csum[c] != 0) { coset_ok = false; break; }
        }
    }

    // Union-Find check
    vector<int> parent(N);
    vector<char> val(N, 0);
    vector<uint8_t> isP(N, 0);
    iota(parent.begin(), parent.end(), 0);
    for (int p : P) isP[p] = 1;
    auto find_root = [&](int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (int j = 0; j < N; j++) {
        if (!isP[j]) {
            for (int r = 1; r < k; r++) {
                int r1 = find_root(j);
                int r2 = find_root((j + d[r]) % N);
                if (r1 != r2) parent[r1] = r2;
            }
        }
    }
    for (int t = 0; t < n; t++) {
        int p = P[t];
        for (int r = 0; r < k; r++) {
            int pos = (p + d[r]) % N;
            int rt = find_root(pos);
            if (val[rt] == 0) val[rt] = ws[r][t];
            else if (val[rt] != ws[r][t]) return false;
        }
    }
    out_S.assign(N, '0');
    zero_only = true;
    for (int j = 0; j < N; j++) {
        int rt = find_root(j);
        out_S[j] = (val[rt] == 0 ? '0' : val[rt]);
        if (!isP[j] && out_S[j] != '0') zero_only = false;
    }
    return true;
}

void test_ternary_k3_n3() {
    cout << "=== Ternary k=3, n=3 (permutations of 012) ===" << endl;
    vector<string> perms;
    string s = "012";
    do { perms.push_back(s); } while (next_permutation(s.begin(), s.end()));
    int W = perms.size();
    for (int i = 0; i < W; i++)
    for (int j = i + 1; j < W; j++)
    for (int l = j + 1; l < W; l++) {
        vector<string> ws = {perms[i], perms[j], perms[l]};
        // Check up to N=20
        bool found = false, alg_any = false, calg_any = false;
        int fN = -1, fd2 = -1, fd3 = -1;
        vector<int> fP; string fS;
        for (int N = 3; N <= 20 && !found; N++) {
            vector<int> P(3); P[0] = 0;
            for (int p1 = 1; p1 < N && !found; p1++)
            for (int p2 = p1 + 1; p2 < N && !found; p2++) {
                P[1] = p1; P[2] = p2;
                for (int d2 = 1; d2 < N && !found; d2++)
                for (int d3 = 1; d3 < N && !found; d3++) {
                    if (d2 == d3) continue;
                    bool aok, cok, zonly;
                    string S;
                    if (check_uf_and_alg(ws, N, P, {0, d2, d3}, aok, cok, S, zonly)) {
                        found = true; fN = N; fd2 = d2; fd3 = d3; fP = P; fS = S;
                    }
                    if (aok) alg_any = true;
                    if (cok) calg_any = true;
                }
            }
        }
        cout << "  (" << ws[0] << "," << ws[1] << "," << ws[2] << "): ";
        if (found) cout << "YES N=" << fN << " d=(" << fd2 << "," << fd3 << ") S=" << fS << "\n";
        else cout << "NO up to N=20 [alg=" << alg_any << " coset_alg=" << calg_any << "]\n";
    }
}

void inspect_n456_alg_vs_uf() {
    cout << "\n=== Checking alg_ok vs UF and 0-CE on n=4,5,6 binary triples ===" << endl;
    vector<vector<string>> cases = {
        // n=4 YES
        {"0011","0101","1010"},
        {"0011","0110","1001"},
        // n=5 YES
        {"00011","00110","11000"},
        {"00011","01001","10100"},
        {"00101","01001","10010"},
        // n=6 selected interesting YES (especially N=8,9,10 and #neck=3)
        {"000011","010100","101000"},
        {"000101","010010","101000"},
        {"000111","001101","110010"},
        {"000111","010101","101010"},
        {"000111","011001","101100"},
        {"000111","011010","101001"},
        {"000111","011010","110001"},
        {"000111","011100","101010"},
        {"001011","010101","100110"},
        {"001011","010101","101010"},
        {"001011","010101","101100"},
        {"001011","010110","101001"},
    };
    for (auto& ws : cases) {
        int n = ws[0].size();
        int maxN = (n <= 5 ? 14 : 12);
        int minN = -1, minN0 = -1, minN1 = -1;
        int min_d2 = -1, min_d3 = -1;
        vector<int> minP; string minS;
        int cnt_alg_fail = 0, cnt_calg_fail = 0;
        int sample_N = -1, sample_d2 = -1, sample_d3 = -1;
        vector<int> sample_P;
        for (int N = n; N <= maxN; N++) {
            vector<int> P(n); P[0] = 0;
            function<void(int,int)> dfs = [&](int idx, int st) {
                if (idx == n) {
                    for (int d2 = 1; d2 < N; d2++)
                    for (int d3 = 1; d3 < N; d3++) {
                        if (d2 == d3) continue;
                        bool aok, cok, zonly;
                        string S;
                        bool ok = check_uf_and_alg(ws, N, P, {0, d2, d3}, aok, cok, S, zonly);
                        if (ok) {
                            if (minN == -1) { minN = N; min_d2 = d2; min_d3 = d3; minP = P; minS = S; }
                            if (zonly && minN0 == -1) minN0 = N;
                            // also check 1-only
                            bool one_only = true;
                            vector<uint8_t> isP(N, 0); for (int p : P) isP[p] = 1;
                            // Wait: unforced components were set to '0', so re-check if all forced non-P are '1'
                            // Quick check directly:
                            vector<int> parent(N); vector<char> val(N, 0);
                            iota(parent.begin(), parent.end(), 0);
                            auto fr = [&](int x){ while(parent[x]!=x){parent[x]=parent[parent[x]];x=parent[x];} return x; };
                            for (int j=0;j<N;j++) if(!isP[j]) {
                                int a=fr(j), b=fr((j+d2)%N); if(a!=b) parent[a]=b;
                                a=fr(j); b=fr((j+d3)%N); if(a!=b) parent[a]=b;
                            }
                            for (int t=0;t<n;t++) for (int r=0;r<3;r++) val[fr((P[t]+(r==0?0:(r==1?d2:d3)))%N)] = ws[r][t];
                            for (int j=0;j<N;j++) if (!isP[j] && val[fr(j)] == '0') one_only = false;
                            if (one_only && minN1 == -1) minN1 = N;
                        } else {
                            if (aok) cnt_alg_fail++;
                            if (cok) {
                                cnt_calg_fail++;
                                if (sample_N == -1) { sample_N = N; sample_d2 = d2; sample_d3 = d3; sample_P = P; }
                            }
                        }
                    }
                    return;
                }
                for (int pos = st; pos <= N - (n - idx); pos++) {
                    P[idx] = pos;
                    dfs(idx + 1, pos + 1);
                }
            };
            dfs(1, 1);
        }
        cout << "  (" << ws[0] << "," << ws[1] << "," << ws[2] << "): "
             << "minN=" << minN << " d=(" << min_d2 << "," << min_d3 << ") g=" << std::gcd(minN, std::gcd(min_d2, min_d3))
             << " P=[";
        for (int i=0;i<n;i++) cout << minP[i] << (i+1<n?",":"");
        cout << "] S=" << minS
             << " 0CE=" << minN0 << " 1CE=" << minN1
             << " alg_fail=" << cnt_alg_fail << " calg_fail=" << cnt_calg_fail;
        if (sample_N != -1) {
            cout << " [ex_calg_fail N=" << sample_N << " d=(" << sample_d2 << "," << sample_d3 << ") P=(";
            for (int i=0;i<n;i++) cout << sample_P[i] << (i+1<n?",":"");
            cout << ")]";
        }
        cout << "\n";
    }
}

int main() {
    test_ternary_k3_n3();
    inspect_n456_alg_vs_uf();
    return 0;
}
