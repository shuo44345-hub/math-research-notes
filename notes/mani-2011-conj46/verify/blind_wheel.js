// Independent trace-vs-graphic-nullity regression. Not a proof premise.
function mul(A,B){return A.map(row=>row.map((_,j)=>row.reduce((s,v,k)=>s+v*B[k][j],0)))}
function mat(s,x){const z=Array.from({length:4},()=>Array(4).fill(0));for(let c=0;c<2;c++)for(let a=0;a<2;a++)for(let d=0;d<2;d++){const aa=d===c?+(a||s===c):+(s===d);z[2*c+a][2*d+aa]+=s===c&&a?x:1}return z}
function plus(A,B){return A.map((r,i)=>r.map((v,j)=>v+B[i][j]))}
function neg(A){return A.map(r=>r.map(x=>-x))}
function evalMatrix(n,mask,e,f,x){let I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>+(i===j)));for(let v=0;v<n;v++){let M=v===e||v===f?plus(mat(0,x),neg(mat(1,x))):mask>>v&1?plus(mat(0,x),mat(1,x)):mat(-1,x);I=mul(I,M)}return I.reduce((s,r,i)=>s+r[i],0)+2*(x-2)}
function brute(n,mask,e,f,x){const E=Array.from({length:n},(_,v)=>[v,(v+1)%n]);for(let v=0;v<n;v++)if(mask>>v&1&&v!==e&&v!==f)E.push([v,n]);let count=0;for(let s=0;s<1<<E.length;s++)for(let u=0;u<2;u++)for(let v=0;v<2;v++){let cycles=0;for(let c=0;c<2;c++){let p=Array.from({length:n+1},(_,i)=>i);function root(i){while(p[i]!==i)i=p[i];return i}function add(a,b){a=root(a);b=root(b);if(a===b)cycles++;else p[a]=b}for(let i=0;i<E.length;i++)if((s>>i&1)===c)add(...E[i]);if(u===c)add(e,n);if(v===c)add(f,n)}count+=(u===v?1:-1)*x**cycles}return count}
let runs=0;for(let n=3;n<=6;n++)for(let mask=0;mask<1<<n;mask++)for(let e=0;e<n;e++)if(mask>>e&1)for(let f=e+1;f<n;f++)if(mask>>f&1)for(let x of [0,1,2]){const a=evalMatrix(n,mask,e,f,x),b=brute(n,mask,e,f,x);if(a!==b)throw new Error(JSON.stringify({n,mask,e,f,x,a,b}));runs++}
console.log("PASS trace versus DSU nullity:",runs,"evaluations over all rim lengths 3..6, all spoke subsets, marked pairs and x=0,1,2");
