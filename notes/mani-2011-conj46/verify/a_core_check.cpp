// Independent exhaustive check for cyclomatic number <= 6.
// Unlike b_core_check.cpp, enumerate edge subsets of fixed size and use
// component flood fills on color-induced adjacency bitsets, not rank DP.
#include <cassert>
#include <array>
#include <vector>
#include <utility>
#include <iostream>
#include <cstdint>
using namespace std;
using E=pair<int,int>;
int n,d; vector<E> avail,ed; array<unsigned,9> adj;
uint64_t cases=0,colors=0;
int comp(const array<unsigned,9>& a){unsigned left=(1u<<n)-1; int c=0;
 while(left){++c;unsigned f=left&-left;left^=f;while(f){unsigned t=f&-f;f^=t;unsigned u=__builtin_ctz(t);unsigned newv=a[u]&left;f|=newv;left^=newv;}}return c;
}
void add(array<unsigned,9>& a,E e){a[e.first]|=1u<<e.second;a[e.second]|=1u<<e.first;}
void verify(){
 for(int i=0;i<n;i++)if(__builtin_popcount(adj[i])<3)return;
 ++cases;int m=ed.size();assert(ed[0]==E(0,1)&&ed[1]==E(0,2));
 array<int64_t,19> h{};
 for(unsigned s=0;s<(1u<<(m-2));s++){
  array<unsigned,9> ar{},ab{};for(int j=2;j<m;j++)add((s>>(j-2)&1)?ar:ab,ed[j]);
  add(ar,ed[0]);auto as=ar,bs=ab;add(as,ed[1]);add(bs,ed[1]);
  // rank sum = 2n - sum(component counts); compare lower component tails.
  int l=comp(as)+comp(ab),r=comp(ar)+comp(bs);--h[l];++h[r];
 }
 colors+=1u<<(m-2);int64_t s=0;for(auto w:h){s+=w;if(s<0){cerr<<"failed n="<<n<<" d="<<d<<"\n";abort();}}assert(s==0);
}
void pick(int pos,int k){if(!k){verify();return;}if(k>(int)avail.size()-pos)return;
 for(int j=pos;j+k<=(int)avail.size();j++){E e=avail[j];ed.push_back(e);add(adj,e);pick(j+1,k-1);adj[e.first]^=1u<<e.second;adj[e.second]^=1u<<e.first;ed.pop_back();}
}
int main(){for(n=5;n<=9;n++)for(d=4;d<n&&d+3*(n-1)<=2*(n+5);d++){
 uint64_t c0=cases,t0=colors;avail.clear();ed.clear();adj.fill(0);
 for(int j=1;j<=d;j++){ed.push_back({0,j});add(adj,{0,j});}
 for(int i=1;i<n;i++)for(int j=i+1;j<n;j++)if(i!=1||j!=2)avail.emplace_back(i,j);
 int minm=(d+3*(n-1)+1)/2;for(int m=minm;m<=n+5;m++)pick(0,m-d);
 cout<<"n="<<n<<" hub_degree="<<d<<" cores="<<cases-c0<<" colorings="<<colors-t0<<"\n";
 }cout<<"PASS cores="<<cases<<" two-colorings="<<colors<<" independent component flood fills="<<4*colors<<"\n";}
