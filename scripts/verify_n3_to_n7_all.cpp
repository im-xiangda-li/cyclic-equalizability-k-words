#include <bits/stdc++.h>
using namespace std;

// Exhaustively enumerate all canonical reduced binary triples for n=3,4,5,6,7,
// find minimal cyclic equalization for YES cases, and LITERALLY verify every YES witness
// by reconstructing u_0..u_n and checking exact cyclic shifts!

bool verify_literal(const vector<string>& ws, int N, const vector<int>& P, const vector<int>& ds, const string& S) {
    int k = ws.size(), n = ws[0].size();
    if ((int)S.size() != N || (int)P.size() != n) return false;
    for (int i = 0; i + 1 < n; i++) if (P[i] >= P[i+1]) return false;
    vector<string> u(n + 1);
    int prev = 0;
    for (int t = 0; t < n; t++) {
        u[t] = S.substr(prev, P[t] - prev);
        prev = P[t] + 1;
    }
    u[n] = S.substr(prev, N - prev);
    for (int r = 0; r < k; r++) {
        string wp = u[0];
        for (int t = 0; t < n; t++) { wp.push_back(ws[r][t]); wp += u[t+1]; }
        int d = ds[r] % N;
        string rot = S.substr(d) + S.substr(0, d);
        if (wp != rot) return false;
    }
    return true;
}

bool solve_triple_N(const string& w1, const string& w2, const string& w3, int N,
                    int& out_d2, int& out_d3, vector<int>& out_P, string& out_S) {
    int n = w1.size();
    vector<int> P(n); P[0] = 0;
    vector<int> parent(N), val(N);
    vector<uint8_t> isP(N);
    auto fr = [&](int x){ while(parent[x]!=x){parent[x]=parent[parent[x]];x=parent[x];} return x; };
    int d12[16], d13[16], d23[16];
    for (int t = 0; t < n; t++) { d12[t]=w2[t]-w1[t]; d13[t]=w3[t]-w1[t]; d23[t]=w3[t]-w2[t]; }
    int acc[64]={0}, touched[64];

    function<bool(int,int)> dfs = [&](int idx, int st) -> bool {
        if (idx == n) {
            for (int d2 = 1; d2 < N; d2++)
            for (int d3 = 1; d3 < N; d3++) {
                if (d2 == d3) continue;
                int tc = 0;
                for (int t = 0; t < n; t++) {
                    int p = P[t];
                    if (d23[t]) { acc[p]+=d23[t]; touched[tc++]=p; }
                    if (d13[t]) { int q=p-d2; if(q<0)q+=N; acc[q]-=d13[t]; touched[tc++]=q; }
                    if (d12[t]) { int q=p-d3; if(q<0)q+=N; acc[q]+=d12[t]; touched[tc++]=q; }
                }
                bool aok = true;
                for (int i=0;i<tc;i++){ if(acc[touched[i]]) aok=false; acc[touched[i]]=0; }
                if (!aok) continue;
                for (int j=0;j<N;j++){ parent[j]=j; val[j]=-1; isP[j]=0; }
                for (int t=0;t<n;t++) isP[P[t]]=1;
                for (int j=0;j<N;j++) if(!isP[j]) {
                    int a=fr(j), b=fr((j+d2)%N); if(a!=b) parent[a]=b;
                    a=fr(j); b=fr((j+d3)%N); if(a!=b) parent[a]=b;
                }
                bool ok = true;
                for (int t=0;t<n&&ok;t++) {
                    int p=P[t];
                    int pos[3]={p,(p+d2)%N,(p+d3)%N};
                    int ch[3]={w1[t]-'0',w2[t]-'0',w3[t]-'0'};
                    for (int r=0;r<3;r++) {
                        int rt=fr(pos[r]);
                        if (val[rt]==-1) val[rt]=ch[r];
                        else if (val[rt]!=ch[r]) { ok=false; break; }
                    }
                }
                if (ok) {
                    out_d2=d2; out_d3=d3; out_P=P;
                    out_S.assign(N, '0');
                    for (int j=0;j<N;j++) { int rt=fr(j); out_S[j] = (val[rt]==-1?'0':char('0'+val[rt])); }
                    return true;
                }
            }
            return false;
        }
        for (int pos = st; pos <= N - (n - idx); pos++) {
            P[idx] = pos;
            if (dfs(idx + 1, pos + 1)) return true;
        }
        return false;
    };
    return dfs(1, 1);
}

string canon_triple(string a, string b, string c) {
    int n = a.size();
    string best = "";
    vector<string> ws = {a, b, c};
    for (int flip = 0; flip < 2; flip++)
    for (int rev = 0; rev < 2; rev++) {
        vector<string> cur = ws;
        for (auto& s : cur) {
            if (flip) for (char& ch : s) ch = (ch=='0'?'1':'0');
            if (rev) reverse(s.begin(), s.end());
        }
        for (int sh = 0; sh < n; sh++) {
            vector<string> rot(3);
            for (int i = 0; i < 3; i++) rot[i] = cur[i].substr(sh) + cur[i].substr(0, sh);
            sort(rot.begin(), rot.end());
            string key = rot[0] + "," + rot[1] + "," + rot[2];
            if (best.empty() || key < best) best = key;
        }
    }
    return best;
}

int main() {
    int grand_yes = 0, grand_no = 0;
    for (int n = 3; n <= 7; n++) {
        set<string> seen;
        int yes = 0, no = 0, max_minN = 0;
        for (int wt = 1; wt <= n / 2; wt++) {
            vector<string> words;
            string s(n - wt, '0'); s += string(wt, '1');
            do { words.push_back(s); } while (next_permutation(s.begin(), s.end()));
            int W = words.size();
            for (int i=0;i<W;i++) for (int j=i+1;j<W;j++) for (int k=j+1;k<W;k++) {
                const string &w1=words[i], &w2=words[j], &w3=words[k];
                bool hc=false;
                for (int c=0;c<n;c++) if (w1[c]==w2[c]&&w2[c]==w3[c]) { hc=true; break; }
                if (hc) continue;
                string key = canon_triple(w1, w2, w3);
                if (!seen.insert(key).second) continue;
                bool found = false;
                int fN=-1, d2=-1, d3=-1; vector<int> P; string S;
                for (int N = n; N <= 13 && !found; N++) {
                    if (solve_triple_N(w1, w2, w3, N, d2, d3, P, S)) { found=true; fN=N; }
                }
                if (found) {
                    assert(verify_literal({w1, w2, w3}, fN, P, {0, d2, d3}, S));
                    yes++;
                    if (fN > max_minN) max_minN = fN;
                } else {
                    no++;
                }
            }
        }
        grand_yes += yes; grand_no += no;
        cout << "n=" << n << ": total_canonical=" << (yes+no)
             << ", YES_literally_verified=" << yes << " (max_minN=" << max_minN << "), NO=" << no << "\n";
    }
    cout << "GRAND TOTAL n=3..7: canonical=" << (grand_yes+grand_no)
         << ", YES_literally_verified=" << grand_yes << ", NO=" << grand_no << endl;
    return 0;
}
