// Exhaustive finite topological cores for Mani Conjecture 46,
// connected cyclomatic rank <= 6. Mathematical reductions are in b_review.md.
// Compile: c++ -O3 -std=c++17 b_core_check.cpp -o b_core_check
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using Edge=pair<int,int>;
using U=uint64_t;
int n, hub_degree;
vector<Edge> edges;
array<int,9> deg;
long long graphs=0, colorings=0, dsu_checks=0;
int minimum_tail=0;

int dsu_rank(const vector<Edge>& es,unsigned mask){
  array<int,9> p{}; iota(p.begin(),p.end(),0);
  auto root=[&](int v){while(p[v]!=v)v=p[v];return v;};
  int r=0;
  for(unsigned j=0;j<es.size();++j)if(mask>>j&1){
    auto [u,v]=es[j];u=root(u);v=root(v);
    if(u!=v){p[v]=u;++r;}
  }
  return r;
}
void check_core(){
  assert(edges[0]==Edge(0,1)&&edges[1]==Edge(0,2));
  assert(deg[0]==hub_degree);
  for(int u=0;u<n;++u)assert(deg[u]>=3);
  assert((int)edges.size()<=n+5);
  ++graphs;
  vector<Edge> R(edges.begin()+2,edges.end());
  unsigned M=1u<<R.size(),full=M-1;
  vector<U> Q(M,0);
  vector<int> r(M,0),gE(M,0),gF(M,0),gEF(M,0);
  for(int v=0;v<n;++v)Q[0]|=(U)v<<(4*v);
  for(unsigned S=1;S<M;++S){
    unsigned j=__builtin_ctz(S),T=S&(S-1);
    auto [u,v]=R[j];
    U old=Q[T];
    U a=(old>>(4*u))&15,b=(old>>(4*v))&15;
    Q[S]=old;r[S]=r[T];
    if(a!=b){
      for(int w=0;w<n;++w)if(((old>>(4*w))&15)==b)
        Q[S]^=(a^b)<<(4*w);
      ++r[S];
    }
  }
  for(unsigned S=0;S<M;++S){
    U a=Q[S]&15,b=(Q[S]>>4)&15,c=(Q[S]>>8)&15;
    gE[S]=(a!=b);gF[S]=(a!=c);
    gEF[S]=(b!=a)+(c!=a&&c!=b);
  }
  array<int,20> l{},h{};
  for(unsigned C=0;C<M;++C){
    unsigned D=full^C;
    int k=r[C]+r[D];
    ++l[k+gEF[C]];
    ++h[k+gE[C]+gF[D]];
    // Independent direct graphic rank oracle on actual marked-edge sets:
    // all cores up to n=6, then first/last/all masks every 200th core.
    if(n<=6 || (graphs%200==0 && (C<16 || C+16>=M))){
      unsigned Cfull=C<<2,Dfull=D<<2;
      assert(r[C]==dsu_rank(edges,Cfull));
      assert(r[C]+gEF[C]==dsu_rank(edges,Cfull|3));
      assert(r[C]+gE[C]==dsu_rank(edges,Cfull|1));
      assert(r[D]+gF[D]==dsu_rank(edges,Dfull|2));
      dsu_checks+=4;
    }
  }
  colorings+=M;
  int sum=0;
  for(int k=19;k>=0;--k){
    sum+=h[k]-l[k];
    if(sum<0){
      cerr<<"counterexample n="<<n<<" d="<<hub_degree<<" threshold="<<k<<" tail="<<sum<<"\n";
      for(auto [u,v]:edges)cerr<<u<<"-"<<v<<" ";
      cerr<<"\n";abort();
    }
    minimum_tail=min(minimum_tail,sum);
  }
  assert(sum==0);
}
// Process one adjacency row at a time. The hub neighbor set is
// normalized to 1,...,d, with marks 01 and 02 and forbidden edge 12.
void enumerate(int i){
  if(i==n){check_core();return;}
  vector<int> possible;
  for(int j=i+1;j<n;++j)if(!(i==1&&j==2))possible.push_back(j);
  for(unsigned S=0;S<(1u<<possible.size());++S){
    int k=__builtin_popcount(S);
    if(deg[i]+k<3 || (int)edges.size()+k>n+5)continue;
    deg[i]+=k;
    for(unsigned j=0;j<possible.size();++j)if(S>>j&1){
      ++deg[possible[j]];edges.emplace_back(i,possible[j]);
    }
    int deficit=0;
    for(int j=i+1;j<n;++j)deficit+=max(0,3-deg[j]);
    if(deficit<=2*(n+5-(int)edges.size()))enumerate(i+1);
    for(int j=(int)possible.size()-1;j>=0;--j)if(S>>j&1){
      --deg[possible[j]];edges.pop_back();
    }
    deg[i]-=k;
  }
}
int main(){
  for(n=5;n<=9;++n){
    for(hub_degree=4;hub_degree<n&&hub_degree+3*(n-1)<=2*(n+5);++hub_degree){
      long long a=graphs,b=colorings;
      edges.clear();deg.fill(0);
      for(int j=1;j<=hub_degree;++j){edges.emplace_back(0,j);++deg[0];++deg[j];}
      enumerate(1);
      cout<<"n="<<n<<" hub_degree="<<hub_degree<<" cores="<<graphs-a
          <<" colorings="<<colorings-b<<"\n";
    }
  }
  cout<<"PASS cores="<<graphs<<" two-colorings="<<colorings
      <<" independent DSU queries="<<dsu_checks<<" minimum_tail="<<minimum_tail<<"\n";
}
