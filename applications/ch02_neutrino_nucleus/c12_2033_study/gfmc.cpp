// Variational and lattice fixed-node Green's-function Monte Carlo for the SU(4)-averaged contact model on L^3.
// Nuclei with n nucleons in each of S = 4 species (A = 4, 8, 12), or the A = 3 state with one in each of S = 3.
// H = sum_i 6t - t sum_hops + C sum_pairs delta + D sum_triples delta. Hop amplitudes are -t.
//
// Trial state (translation invariant, total momentum zero, antisymmetric in each species):
//   Psi_T = prod_{all pairs} g(r) * sum_{assignments} signs * prod_{clusters} psi4(cluster) prod_{pairs in cluster} f/g
// psi4 is the exact four-body ground state of ed4.cpp on the same lattice, so Psi_T is exact for n = 1 with f = 1.
// For A = 4 all amplitudes are positive and the projection is exact. For A = 8, 12 the fixed-node energy is an upper bound
// (ten Haaf et al., PRB 51, 13039 (1995)).
//
// Usage: gfmc key=value ...   see main(). JSON on stdout, progress on stderr.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <omp.h>
using namespace std;
struct RNG{ uint64_t s[4]; static uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
  void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
  uint64_t next(){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
  double u(){return (next()>>11)*(1.0/9007199254740992.0);} int i(int n){return (int)(u()*n);} };
int L,N,n,S,A; double t=10.5794,C,D3;
vector<int> nb,df; vector<float> tab; vector<double> eg,eh; vector<int> cls; int ncls; vector<int> clsd2; bool useF;
vector<double> pg,pf;                     // log pair functions by distance class: between clusters, inside a cluster
inline int dif(int a,int b){return df[a*N+b];}
void setpars(){ for(int s=0;s<N;s++){ eg[s]=exp(pg[cls[s]]); eh[s]=exp(pf[cls[s]]-pg[cls[s]]);} }
struct W{ int p[4][3]; double F[81]; double psi,J; double w; };
inline double quart(const int*q){           // cluster amplitude of sites q[0..S-1]
  if(S==4){ int a=dif(q[0],q[3]),b=dif(q[1],q[3]),c=dif(q[2],q[3]);
    double x=useF?tab[((size_t)a*N+b)*N+c]:1.0;
    return x*eh[a]*eh[b]*eh[c]*eh[dif(q[0],q[1])]*eh[dif(q[0],q[2])]*eh[dif(q[1],q[2])]; }
  return eh[dif(q[0],q[1])]*eh[dif(q[0],q[2])]*eh[dif(q[1],q[2])]; }
inline int id(int a,int b,int c,int d){return ((a*n+b)*n+c)*n+d;}
double hyper2(const double*F,int a0,int a1,int b0,int b1,int c0,int c1,int d0,int d1){
  double s=0; for(int m=0;m<8;m++){ int x0=m&1?b1:b0,x1=m&1?b0:b1,y0=m&2?c1:c0,y1=m&2?c0:c1,z0=m&4?d1:d0,z1=m&4?d0:d1;
    double v=F[id(a0,x0,y0,z0)]*F[id(a1,x1,y1,z1)]; s+=(__builtin_popcount(m)&1)?-v:v; } return s; }
const int REM[3][2]={{1,2},{0,2},{0,1}};
double cof(const double*F,int a,int b,int c,int d){
  if(n==1) return 1; if(n==2){ double v=F[id(1-a,1-b,1-c,1-d)]; return ((a+b+c+d)&1)?-v:v; }
  double v=hyper2(F,REM[a][0],REM[a][1],REM[b][0],REM[b][1],REM[c][0],REM[c][1],REM[d][0],REM[d][1]);
  return ((a+b+c+d)&1)?-v:v; }
double psum(const double*F){ if(S==3||n==1) return F[0]; double s=0; for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++) s+=F[id(0,b,c,d)]*cof(F,0,b,c,d); return s; }
void full(W&w){
  if(S==3){ int q[3]={w.p[0][0],w.p[1][0],w.p[2][0]}; w.F[0]=quart(q); }
  else for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++){ int q[4]={w.p[0][a],w.p[1][b],w.p[2][c],w.p[3][d]}; w.F[id(a,b,c,d)]=quart(q); }
  double j=1; for(int x=0;x<A;x++)for(int y=x+1;y<A;y++) j*=eg[dif(w.p[x/n][x%n],w.p[y/n][y%n])]; w.J=j; w.psi=psum(w.F); }
double pot(const W&w){ int e2=0,e3=0; int s[12]; for(int x=0;x<A;x++) s[x]=w.p[x/n][x%n];
  for(int x=0;x<A;x++)for(int y=x+1;y<A;y++) if(s[x]==s[y]){e2++; for(int z=y+1;z<A;z++) if(s[z]==s[x])e3++;} return C*e2+D3*e3; }
// -<Psi|[V,[V,K]]|Psi> local estimator: t sum_hops ratio (V'-V)^2. In an eigenstate of H, <[K,[K,V]]> = <[V,[V,K]]>, so
// the second-order product formula shifts the ground energy by dt^2 <W>, <W> = -<[V,[V,K]]>/24.
double vsite(int m){ return C*m*(m-1)/2.+D3*m*(m-1)*(m-2)/6.; }
double wloc(const W&w,const double*r){ int occ[13]={0},st[12],ns=0; auto cnt=[&](int s){for(int k=0;k<ns;k++)if(st[k]==s)return occ[k];return 0;};
  for(int x=0;x<A;x++){int s=w.p[x/n][x%n];int k=0;for(;k<ns&&st[k]!=s;k++);if(k==ns){st[ns]=s;occ[ns++]=0;}occ[k]++;}
  double z=0; for(int x=0;x<A;x++){int s=w.p[x/n][x%n],a=cnt(s);for(int d=0;d<6;d++){int b=cnt(nb[6*s+d]);double dv=vsite(a-1)+vsite(b+1)-vsite(a)-vsite(b);z+=r[6*x+d]*dv*dv;}} return t*z/24; }
// cofactors of particle (s,i): cf[n^3], ordered by the other three species
void cofs(const W&w,int s,int i,double*cf){ int m=0; for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){ int q[4]; int o[3]={x,y,z}; for(int k=0,r=0;k<4;k++) q[k]=k==s?i:o[r++]; cf[m++]=cof(w.F,q[0],q[1],q[2],q[3]); } }
double ratio(const W&w,int s,int i,int site,const double*cf,double*newF){  // Psi(new)/Psi(old); newF gets the n^3 new entries
  for(int k=0;k<n;k++) if(k!=i&&w.p[s][k]==site) return 0;
  double ps; if(S==3){ int q[3]={w.p[0][0],w.p[1][0],w.p[2][0]}; q[s]=site; ps=newF[0]=quart(q); }
  else { ps=0; int m=0; for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){ int o[3]={x,y,z},q[4]; for(int k=0,r=0;k<4;k++) if(k==s)q[k]=site; else {q[k]=w.p[k][o[r]];r++;} newF[m]=quart(q); ps+=newF[m]*cf[m]; m++; } }
  int old=w.p[s][i]; double j=1; for(int k=0;k<S;k++)for(int m=0;m<n;m++) if(k!=s||m!=i) j*=eg[dif(site,w.p[k][m])]/eg[dif(old,w.p[k][m])];
  return j*ps/w.psi; }
double eloc(const W&w,double*r,double&sf){ // local energy; r[6A] ratios; sf = sign-flip sum
  double s=0; sf=0; double cf[27],nf[27]; int m=0;
  for(int k=0;k<S;k++)for(int i=0;i<n;i++){ cofs(w,k,i,cf); for(int d=0;d<6;d++){ double x=ratio(w,k,i,nb[6*w.p[k][i]+d],cf,nf); r[m++]=x; s+=x; if(x<0) sf-=x; } }
  return 6*t*A+pot(w)-t*s; }
void sweep(W&w,RNG&g,int moves,long&acc){ double cf[27],nf[27]; for(int m=0;m<moves;m++){ int s=g.i(S),i=g.i(n); int site=w.p[s][i]; int h=1+(g.u()<0.3)+(g.u()<0.1)*2; for(int k=0;k<h;k++) site=nb[6*site+g.i(6)];
    if(site==w.p[s][i]) continue; cofs(w,s,i,cf); double r=ratio(w,s,i,site,cf,nf); if(r*r>g.u()){ w.p[s][i]=site; full(w); acc++; } } }
void start(W&w,RNG&g){ for(;;){ for(int c=0;c<n;c++){ int s0=g.i(N); for(int s=0;s<S;s++) w.p[s][c]=g.u()<0.4?s0:nb[6*s0+g.i(6)]; } bool ok=true; for(int s=0;s<S;s++)for(int a=0;a<n;a++)for(int b=a+1;b<n;b++) if(w.p[s][a]==w.p[s][b]) ok=false; if(!ok)continue; full(w); if(fabs(w.psi)>0) return; } }
bool solve(vector<double> a,vector<double> b,int m,vector<double>&x){ for(int i=0;i<m;i++){ int p=i; for(int j=i;j<m;j++) if(fabs(a[j*m+i])>fabs(a[p*m+i]))p=j; if(fabs(a[p*m+i])<1e-14) return false; if(p!=i){for(int k=0;k<m;k++)swap(a[p*m+k],a[i*m+k]);swap(b[p],b[i]);} for(int j=i+1;j<m;j++){double f=a[j*m+i]/a[i*m+i];for(int k=i;k<m;k++)a[j*m+k]-=f*a[i*m+k];b[j]-=f*b[i];}} x.assign(m,0); for(int i=m-1;i>=0;i--){double s=b[i];for(int k=i+1;k<m;k++)s-=a[i*m+k]*x[k];x[i]=s/a[i*m+i];} return true; }
int main(int argc,char**argv){
  map<string,string> o; for(int i=1;i<argc;i++){string s(argv[i]);auto p=s.find('=');o[s.substr(0,p)]=s.substr(p+1);}
  auto gd=[&](const char*k,double d){return o.count(k)?atof(o[k].c_str()):d;};
  L=(int)gd("L",8); n=(int)gd("n",1); S=(int)gd("S",4); A=n*S; C=gd("C",-87.910959629); D3=gd("D",126.95408872); N=L*L*L;
  int M=(int)gd("walkers",1000), eq=(int)gd("eq",300), nopt=(int)gd("opt",0), nvmc=(int)gd("vmc",50); double beta=gd("beta",1.0), dB=gd("dbeta",0.01); long seed=(long)gd("seed",1);
  int nblk=(int)gd("reps",1); double eqb=gd("eqbeta",beta/2);
  useF=o.count("psi4")>0; if(useF){ tab.resize((size_t)N*N*N); FILE*f=fopen(o["psi4"].c_str(),"rb"); if(!f||fread(tab.data(),4,tab.size(),f)!=tab.size()){fprintf(stderr,"psi4 read failed\n");return 1;} fclose(f); float m=0; for(float x:tab)m=max(m,x); if(m<=0) for(float&x:tab)x=-x; m=0; for(float x:tab)m=max(m,fabsf(x)); for(float&x:tab)x=fabsf(x)/m; }
  nb.resize(6*N); df.resize((size_t)N*N); cls.resize(N); eg.resize(N); eh.resize(N);
  auto co=[&](int s,int*x){x[0]=s/(L*L);x[1]=(s/L)%L;x[2]=s%L;};
  vector<int> d2(N); for(int s=0;s<N;s++){int x[3];co(s,x);for(int k=0;k<6;k++){int q[3]={x[0],x[1],x[2]};q[k/2]=(q[k/2]+(k%2?1:L-1))%L;nb[6*s+k]=(q[0]*L+q[1])*L+q[2];} d2[s]=0;for(int k=0;k<3;k++){int d=min(x[k],L-x[k]);d2[s]+=d*d;} for(int b=0;b<N;b++){int y[3];co(b,y);df[(size_t)s*N+b]=(((x[0]-y[0]+L)%L)*L+(x[1]-y[1]+L)%L)*L+(x[2]-y[2]+L)%L;}}
  { vector<int> u(d2); sort(u.begin(),u.end()); u.erase(unique(u.begin(),u.end()),u.end()); vector<int> edge={0,1,2,3,4,5,6,8,9,10,12,14,17,22,1000}; // class = lower edge bin
    clsd2.clear(); vector<int> map2(1001,0); int c=-1; int le=-1; for(int d:u){ int e=0; while(e+1<(int)edge.size()&&edge[e+1]<=d) e++; if(e!=le){c++;le=e;clsd2.push_back(d);} map2[d]=c; } ncls=c+1; for(int s=0;s<N;s++)cls[s]=map2[d2[s]]; }
  pg.assign(ncls,0); pf.assign(ncls,0);
  if(o.count("pars")){ FILE*f=fopen(o["pars"].c_str(),"r"); if(f){ for(double&x:pg) if(fscanf(f,"%lf",&x)!=1)x=0; for(double&x:pf) if(fscanf(f,"%lf",&x)!=1)x=0; fclose(f);} }
  if(o.count("f0")) pf[0]=gd("f0",0);
  if(!useF&&!o.count("pars")){ for(int c=0;c<ncls;c++) pf[c]=pg[c]=-0.75*sqrt((double)clsd2[c]); if(n==1) for(int c=0;c<ncls;c++) pg[c]=0; }
  if(o.count("eval")){ // read int16 configurations (12 per record), write log|Psi_T| and sign as doubles
    setpars(); FILE*f=fopen(o["eval"].c_str(),"rb"); vector<int16_t> q; int16_t r[12]; while(fread(r,2,12,f)==12) q.insert(q.end(),r,r+12); fclose(f); long m=q.size()/12; vector<double> z(2*m);
    #pragma omp parallel for
    for(long i=0;i<m;i++){ W v; bool bad=false; for(int x=0;x<A;x++) v.p[x/n][x%n]=q[12*i+x]; for(int k=0;k<S;k++)for(int a=0;a<n;a++)for(int b=a+1;b<n;b++) if(v.p[k][a]==v.p[k][b]) bad=true; full(v); z[2*i]=bad||v.psi==0?-1e300:log(fabs(v.psi))+log(v.J); z[2*i+1]=v.psi>0?1:-1; }
    f=fopen(o["out"].c_str(),"wb"); fwrite(z.data(),8,z.size(),f); fclose(f); return 0; }
  setpars(); vector<W> w(M); vector<RNG> g(M); for(int i=0;i<M;i++){g[i].seed(seed*1000003ULL+i);start(w[i],g[i]);}
  long acc=0; const int mv=4*A;
  auto therm=[&](int k){
    #pragma omp parallel for schedule(dynamic,8) reduction(+:acc)
    for(int i=0;i<M;i++){ long a=0; for(int j=0;j<k;j++) sweep(w[i],g[i],mv,a); acc+=a; } };
  therm(eq);
  // ---- optimization: stochastic reconfiguration on pair functions (last class fixed)
  int np=(n>1?2:1)*(ncls-1);
  for(int it=0;it<nopt;it++){
    setpars();
    #pragma omp parallel for
    for(int i=0;i<M;i++) full(w[i]);
    therm(it?15:60); vector<double> O((size_t)M*np),El(M); double delta=1e-4;
    #pragma omp parallel for schedule(dynamic,8)
    for(int i=0;i<M;i++){ double r[72],sf; El[i]=eloc(w[i],r,sf); double base=w[i].psi;
      // d ln Psi / d pf_c and / d pg_c by finite differences on the tensor: count intra pairs of each class per entry
      static thread_local vector<int> cnt; cnt.assign(81*ncls,0); int ne=S==3?1:n*n*n*n;
      if(S==3){ int q[3]={w[i].p[0][0],w[i].p[1][0],w[i].p[2][0]}; for(int x=0;x<3;x++)for(int y=x+1;y<3;y++)cnt[cls[dif(q[x],q[y])]]++; }
      else for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++){int q[4]={w[i].p[0][a],w[i].p[1][b],w[i].p[2][c],w[i].p[3][d]};int e=id(a,b,c,d);for(int x=0;x<4;x++)for(int y=x+1;y<4;y++)cnt[e*ncls+cls[dif(q[x],q[y])]]++;}
      vector<int> all(ncls,0); for(int x=0;x<A;x++)for(int y=x+1;y<A;y++) all[cls[dif(w[i].p[x/n][x%n],w[i].p[y/n][y%n])]]++;
      double F2[81]; for(int c=0;c<ncls-1;c++){ for(int e=0;e<ne;e++) F2[e]=w[i].F[e]*(1+delta*cnt[e*ncls+c]); double dl=(psum(F2)/base-1)/delta; O[(size_t)i*np+c]=dl; if(n>1) O[(size_t)i*np+ncls-1+c]=all[c]-dl; } }
    vector<double> mo(np,0),fv(np,0),SS((size_t)np*np,0); double me=0,ve=0; 
    // clip outliers of the local energy for the force only
    vector<double> se(El); sort(se.begin(),se.end()); double med=se[M/2],wid=se[(int)(0.84*M)]-se[(int)(0.16*M)]; for(int i=0;i<M;i++){me+=El[i]/M;}
    vector<double> Ec(El); double mc=0; for(double&x:Ec){x=min(max(x,med-5*wid),med+5*wid);mc+=x/M;} for(double x:El)ve+=(x-me)*(x-me)/M;
    for(int i=0;i<M;i++)for(int k=0;k<np;k++)mo[k]+=O[(size_t)i*np+k]/M;
    for(int i=0;i<M;i++)for(int k=0;k<np;k++){double a=O[(size_t)i*np+k]-mo[k];fv[k]-=a*(Ec[i]-mc)/M;for(int q=0;q<np;q++)SS[k*np+q]+=a*(O[(size_t)i*np+q]-mo[q])/M;}
    for(int k=0;k<np;k++) SS[k*np+k]=SS[k*np+k]*1.02+2e-3; vector<double> x; solve(SS,fv,np,x); double step=gd("sr",0.02); double mx=0; for(double y:x)mx=max(mx,fabs(y*step)); if(mx>0.15) step*=0.15/mx;
    for(int c=0;c<ncls-1;c++){pf[c]+=step*x[c]; if(n>1)pg[c]+=step*x[ncls-1+c];}
    fprintf(stderr,"opt %d E %.3f +- %.3f sd %.2f\n",it,me,sqrt(ve/M),sqrt(ve)); }
  setpars();
  #pragma omp parallel for
  for(int i=0;i<M;i++) full(w[i]);
  if(nopt){ if(o.count("save")){ FILE*f=fopen(o["save"].c_str(),"w"); for(double x:pg)fprintf(f,"%.8f ",x); fprintf(f,"\n"); for(double x:pf)fprintf(f,"%.8f ",x); fprintf(f,"\n"); fclose(f);} therm(80); }
  // ---- VMC energy
  vector<double> be,bw; double e2=0; acc=0; long tot=0; FILE*dv=o.count("dumpv")?fopen(o["dumpv"].c_str(),"wb"):0;
  auto dump=[&](FILE*f){ for(int i=0;i<M;i++){ double lp=log(fabs(w[i].psi))+log(w[i].J); double sg=w[i].psi>0?1:-1; double r[3]={lp,sg,w[i].w}; int16_t p[12]={0}; for(int x=0;x<A;x++)p[x]=w[i].p[x/n][x%n]; fwrite(r,8,3,f); fwrite(p,2,12,f);} };
  for(int b=0;b<nvmc;b++){ therm(4); tot+=(long)M*4*mv; double s=0,s2=0,sw=0;
    #pragma omp parallel for schedule(dynamic,8) reduction(+:s,s2,sw)
    for(int i=0;i<M;i++){double r[72],sf;w[i].w=1;double e=eloc(w[i],r,sf);s+=e;s2+=e*e;sw+=wloc(w[i],r);} bw.push_back(sw/M); be.push_back(s/M); e2+=s2/M/nvmc; if(dv&&b%5==0)dump(dv); }
  double ev=0,ee=0; for(double x:be)ev+=x/be.size(); for(double x:be)ee+=(x-ev)*(x-ev); ee=nvmc>1?sqrt(ee/(nvmc-1)/nvmc):0;
  printf("{\"L\":%d,\"A\":%d,\"C\":%.6f,\"D\":%.6f,\"walkers\":%d,\"seed\":%ld,\"E_vmc\":%.5f,\"E_vmc_err\":%.5f,\"sd_local\":%.4f,\"acceptance\":%.3f",L,A,C,D3,M,seed,ev,ee,sqrt(max(0.,e2-ev*ev)),tot?(double)acc/tot:0.); fflush(stdout);
  if(dv)fclose(dv);
  auto me=[&](const vector<double>&v,double&m,double&e){m=e=0;for(double x:v)m+=x/v.size();for(double x:v)e+=(x-m)*(x-m);e=v.size()>1?sqrt(e/(v.size()-1.)/v.size()):0;};
  { double m,e; me(bw,m,e); printf(",\"W_vmc\":%.1f,\"W_vmc_err\":%.1f",m,e); } vector<double> mw;
  // ---- fixed-node projection: Z(beta) = <T|exp(-beta(H-ET))|T>/<T|T> from walkers drawn from Psi_T^2
  double rel=gd("release",0),dR=gd("drel",0.01); int nrel=(int)gd("nrel",20),nr=(int)round(rel/dR);
  vector<vector<double>> rn(nblk*nrel,vector<double>(nr+1)),rd(rn),ra(rn);
  int ns=(int)round(beta/dB); if(beta<=0){printf("}\n");return 0;}
  double ET=gd("ET",ev); vector<vector<double>> En(nblk,vector<double>(ns+1)),Lz(nblk,vector<double>(ns+1)); vector<double> sfav(nblk); FILE*dm=o.count("dumpm")?fopen(o["dumpm"].c_str(),"wb"):0; vector<double> sgn(M);
  for(int rep=0;rep<nblk;rep++){ if(rep) therm(40); double lz=0; for(auto&x:w)x.w=1; double sfa=0; long nsf=0;
    for(int k=0;k<=ns;k++){ double s=0,sw=0,sz=0; vector<double> el(M);
      #pragma omp parallel for schedule(dynamic,4) reduction(+:s,sw,sz)
      for(int i=0;i<M;i++){ double r[72],sf; el[i]=eloc(w[i],r,sf); s+=w[i].w*el[i]; sw+=w[i].w; sz+=w[i].w*wloc(w[i],r); }
      if(k*dB>=eqb&&k%10==0) mw.push_back(sz/sw);
      En[rep][k]=s/sw; Lz[rep][k]=lz+log(sw/M); 
      if(dm&&k*dB>=eqb&&k%(int)max(1.,round(0.1/dB))==0) dump(dm);
      if(k==ns)break;
      // reconfiguration to equal weights
      { lz+=log(sw/M); double u=g[0].u(),c=0; vector<int> pick; pick.reserve(M); int j=0; for(int i=0;i<M;i++){ c+=w[i].w/sw*M; while(j<M&&j+u<c){pick.push_back(i);j++;} } while((int)pick.size()<M)pick.push_back(M-1); vector<W> nw(M); for(int i=0;i<M;i++){nw[i]=w[pick[i]];nw[i].w=1;} w.swap(nw); }
      #pragma omp parallel for schedule(dynamic,4) reduction(+:sfa,nsf)
      for(int i=0;i<M;i++){ double left=dB; double r[72],sf; for(;;){ double e=eloc(w[i],r,sf); sfa+=t*sf;nsf++; double R=0; for(int q=0;q<6*A;q++) if(r[q]>0)R+=r[q]; R*=t; double tau=R>0?-log(1-g[i].u())/R:1e9; double d=min(tau,left); w[i].w*=exp(-d*(e-ET)); left-=d; if(left<=0)break; double x=g[i].u()*R/t; int q=0; for(;q<6*A-1;q++){ if(r[q]>0){x-=r[q]; if(x<=0)break;} } while(r[q]<=0) q--; int pi=q/6; w[i].p[pi/n][pi%n]=nb[6*w[i].p[pi/n][pi%n]+q%6]; full(w[i]); } }
    }
    if(rel>0){ // release: signed hops with guiding |Psi_T|; upper bound that decreases to E0 with tau until the sign is lost
      for(int b=0;b<nrel;b++){ 
        // continue the fixed-node walk a little between releases to decorrelate
        vector<W> v(w); vector<double> sg(M,1.0),lw(M,0.0);
        for(int k=0;k<=nr;k++){ double x1=0,x2=0,x3=0;
          #pragma omp parallel for schedule(dynamic,4) reduction(+:x1,x2,x3)
          for(int i=0;i<M;i++){ double r[72],sf; if(k){ double left=dR; for(;;){ double e=eloc(v[i],r,sf); double R=0; for(int q=0;q<6*A;q++)R+=fabs(r[q]); R*=t; double tau=-log(1-g[i].u())/R,d=min(tau,left); lw[i]-=d*(e-2*t*sf-ET); left-=d; if(left<=0)break; double x=g[i].u()*R/t; int q=0; for(;q<6*A-1;q++){x-=fabs(r[q]);if(x<=0)break;} while(r[q]==0)q--; if(r[q]<0)sg[i]=-sg[i]; int pi=q/6; v[i].p[pi/n][pi%n]=nb[6*v[i].p[pi/n][pi%n]+q%6]; full(v[i]); } }
            double e=eloc(v[i],r,sf),ww=exp(lw[i]); x1+=sg[i]*ww*e; x2+=sg[i]*ww; x3+=ww; }
          rn[rep*nrel+b][k]=x1; rd[rep*nrel+b][k]=x2; ra[rep*nrel+b][k]=x3; }
        // fixed-node decorrelation, 0.05 MeV^-1, with reconfiguration
        for(int k=0;k<5;k++){
          #pragma omp parallel for schedule(dynamic,4)
          for(int i=0;i<M;i++){ double left=0.01; double r[72],sf; for(;;){ double e=eloc(w[i],r,sf); double R=0; for(int q=0;q<6*A;q++) if(r[q]>0)R+=r[q]; R*=t; double tau=R>0?-log(1-g[i].u())/R:1e9; double d=min(tau,left); w[i].w*=exp(-d*(e-ET)); left-=d; if(left<=0)break; double x=g[i].u()*R/t; int q=0; for(;q<6*A-1;q++){ if(r[q]>0){x-=r[q]; if(x<=0)break;} } while(r[q]<=0) q--; int pi=q/6; w[i].p[pi/n][pi%n]=nb[6*w[i].p[pi/n][pi%n]+q%6]; full(w[i]); } }
          double sw=0; for(auto&x:w)sw+=x.w; double u=g[0].u(),c=0; vector<int> pick; int j=0; for(int i=0;i<M;i++){ c+=w[i].w/sw*M; while(j<M&&j+u<c){pick.push_back(i);j++;} } while((int)pick.size()<M)pick.push_back(M-1); vector<W> nw(M); for(int i=0;i<M;i++){nw[i]=w[pick[i]];nw[i].w=1;} w.swap(nw); } } }
    sfav[rep]=sfa/max(1L,nsf); double m=0; int c=0; for(int k=0;k<=ns;k++) if(k*dB>=eqb){m+=En[rep][k];c++;} fprintf(stderr,"rep %d E_mix %.4f  (sign-flip term %.3f MeV)\n",rep,m/c,sfav[rep]); }
  if(dm)fclose(dm);
  vector<double> rm; for(auto&v:En){double m=0;int c=0;for(int k=0;k<=ns;k++)if(k*dB>=eqb){m+=v[k];c++;}rm.push_back(m/c);} double m=0,er=0; for(double x:rm)m+=x/nblk; for(double x:rm)er+=(x-m)*(x-m); er=nblk>1?sqrt(er/(nblk-1)/nblk):0; double sfm=0; for(double x:sfav)sfm+=x/nblk;
  printf(",\"E_fn\":%.5f,\"E_fn_err\":%.5f,\"reps\":%d,\"beta\":%.3f,\"eqbeta\":%.3f,\"dbeta\":%.4f,\"ET\":%.5f,\"sign_flip_MeV\":%.4f,",m,er,nblk,beta,eqb,dB,ET,sfm);
  { double a,e; me(mw,a,e); printf("\"W_mixed\":[%.1f,%.1f],\"beta_grid_E_lnZ\":[",a,e); }
  int st=max(1,ns/100); bool first=true; for(int k=0;k<=ns;k+=st){ double a=0,b=0,va=0,vb=0; for(int r=0;r<nblk;r++){a+=En[r][k]/nblk;b+=Lz[r][k]/nblk;} for(int r=0;r<nblk;r++){va+=pow(En[r][k]-a,2);vb+=pow(Lz[r][k]-b,2);} double q=nblk>1?1./sqrt((nblk-1.)*nblk):0; printf("%s[%.3f,%.4f,%.4f,%.5f,%.5f]",first?"":",",k*dB,a,sqrt(va)*q,b,sqrt(vb)*q); first=false; }
  printf("]"); if(rel>0){ int B=nblk*nrel; printf(",\"release_columns\":\"tau, E, err, average sign, ln<T|exp(-tau(H-ET))|FN>, err\",\"release\":["); for(int k=0;k<=nr;k++){ double a=0,b=0,c=0; for(int i=0;i<B;i++){a+=rn[i][k];b+=rd[i][k];c+=ra[i][k];} double e=a/b,v=0; for(int i=0;i<B;i++){ double q=(a-rn[i][k])/(b-rd[i][k])-e; v+=q*q; } double lb=log(b/M/B),vb=0; for(int i=0;i<B;i++) vb+=pow(rd[i][k]/M-b/M/B,2); vb=B>1?sqrt(vb/(B-1.)/B)/(b/M/B):0; printf("%s[%.3f,%.4f,%.4f,%.5f,%.6f,%.6f]",k?",":"",k*dR,e,sqrt(v*(B-1.)/B),b/c,lb,vb); } printf("]"); }
  printf("}\n"); }
