#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;
using I=__int128_t;
constexpr int L=840, N0=2, DEG=5, LIMIT=100000;
int floor_div(int a,int b){int x=a/b;if(a%b<0)--x;return x;}
int ceil_div(int a,int b){return -floor_div(-a,b);}
struct Term{int j,c,mult;};
long long small_count=0, chambers=0, strips=0, quadrants=0, diffs=0;
vector<I> p;
vector<Term> terms;
I eval(int n,int t){
    I x=0;
    for(auto [j,c,mult]:terms){int k=t-j*n-c;if(k>=0){if(k>LIMIT)throw runtime_error("partition table too short");x+=p[k]*mult;}}
    return x;
}
void check(I x){++diffs;if(x<0)throw runtime_error("negative Newton coefficient");}
template<class F> void line(F f){
    array<I,DEG+1> v{};
    for(int i=0;i<=DEG;++i)v[i]=f(i);
    for(int d=0;d<=DEG;++d){check(v[0]);for(int i=0;i<DEG-d;++i)v[i]=v[i+1]-v[i];}
}
template<class F> void quad(F f){
    I v[DEG+1][DEG+1]{};
    for(int i=0;i<=DEG;++i)for(int j=0;j<=DEG-i;++j)v[i][j]=f(i,j);
    for(int a=0;a<=DEG;++a){
        array<I,DEG+1> row{};
        for(int j=0;j<=DEG-a;++j)row[j]=v[0][j];
        for(int b=0;b<=DEG-a;++b){check(row[0]);for(int j=0;j<DEG-a-b;++j)row[j]=row[j+1]-row[j];}
        for(int i=0;i<DEG-a;++i)for(int j=0;j<DEG-a-i;++j)v[i][j]=v[i+1][j]-v[i][j];
    }
}
void setup(int g){
    const vector<int> W=(g==2)?vector<int>{3,4,5,6,7,8}:vector<int>{1,3,5,6,7,8};
    p.assign(LIMIT+1,0);p[0]=1;
    for(int w:W){assert(L%w==0);for(int t=w;t<=LIMIT;++t)p[t]+=p[t-w];}
    map<pair<int,int>,int> acc;
    for(int mask=0;mask<128;++mask){int j=0,c=0;for(int i=1;i<=7;++i)if(mask>>(i-1)&1){++j;c+=i;}
      if(j<=3)for(int e=0;e<=(g==2);++e)acc[{j,c+e}]+=(j%2?-1:1);}
    terms.clear();for(auto [jc,mult]:acc)if(mult)terms.push_back({jc.first,jc.second,mult});
}
int main(){
 for(int g:{2,4}){
  setup(g);
  for(int n=1;n<2*L*N0;++n)if(gcd(8,n)==g){
   int K=(7*n+g-8)/2;
   for(int t=0;t<=K;++t){if(eval(n,t)<0)throw runtime_error("negative finite strip");++small_count;}
  }
  for(int r=0;r<2*L;++r)if(gcd(8,r)==g)for(int s=0;s<L;++s){
   vector<pair<int,int>> B{{0,0},{7,floor_div(7*r+g-8-2*s,2*L)+1}};
   for(auto [j,c,mult]:terms)if(j||c)B.push_back({2*j,ceil_div(j*r+c-s,L)});
   sort(B.begin(),B.end());B.erase(unique(B.begin(),B.end()),B.end());
   assert(B.front()==make_pair(0,0));assert(B.back().first==7);
   for(size_t v=0;v+1<B.size();++v){
    auto [a,b]=B[v];auto [c,d]=B[v+1];
    int len=(c-a)*N0+d-b-1;
    // At an equal boundary at N0 the chamber is empty there but may open above it.
    assert(len>=-1);++chambers;
    for(int u=0;u<=len;++u){++strips;line([&](int i){int N=N0+i;return eval(2*L*N+r,L*(a*N+b+u)+s);});}
    if(c>a)for(int u=1;u<=c-a;++u){++quadrants;quad([&](int i,int j){int N=N0+i+j+1,T=a*N+b+len+(c-a)*i+u;return eval(2*L*N+r,L*T+s);});}
   }
  }
  cout<<"PASS gcd="<<g<<" cumulative finite="<<small_count<<" chambers="<<chambers<<" strips="<<strips<<" quadrants="<<quadrants<<" differences="<<diffs<<endl;
 }
}
