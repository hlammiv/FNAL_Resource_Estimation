// Charge strength of A = 4n nuclei on L^3 at several lattice momenta in one walk: variational and fixed-node walkers.
// This is ../c12_step_study/wmc.cpp (same potential, trial function, walk and random numbers) with the current
// J_q = (1/Z) sum_p exp(i q x_p) measured for a list of momenta q = 2 pi v / L instead of one. Momenta related by the cubic group form a class
// and are averaged: (n,0,0) for n = 1 .. L/2 (three vectors each), (1,1,0) (six vectors) and (1,1,1) (four vectors).
// H(lam, eta) = H + lam W_a + eta (hop part of K), W_a = -[V,[V,K]]/24, as in wmc.cpp.
// Local estimators, with q_m = psi_T(y_m)/psi_T(x) for the hop m, dV_m = V(y_m) - V(x), dJ_m = J(y_m) - J(x):
//   common:     e  local energy    hop  sum_m q_m    v  V(x)    w  (t/24) sum_m q_m dV_m^2    u1  -t sum_m q_m dV_m    r2  mean square pair distance / 2    w2  w^2
//   per class:  jj  |J|^2
//               us  (t/2) sum_m q_m dV_m (|J(y_m)|^2 - |J|^2)      the Hermitian part of J+J [K,V]
//               m1  -t Re J* sum_m dJ_m q_m                          the energy-weighted sum
//               j2  |(t/12) sum_m q_m dV_m dJ_m|^2                   |(j1 psi_T)/psi_T|^2, j1 = -[[K,V],J]/12
// Each walker carries the history of every J. gg[c][l][b] = sum wt Re J*(k - l) J(k - l - b) is the Euclidean correlator of class c at lag b
// (in projection intervals) seen by the descendants l intervals later: l = 0 is the mixed estimate, larger l goes to the pure one. b = 0 is jj.
// Output: one JSON line per group of variational walkers ("vmc") and per projection interval ("fn"), sums of weight times estimator.
// Usage: wmcq key=value ...   (L n K coef Ns t orb u0..u4 walkers beta eqbeta dbeta therm seed vmc lam eta st c2 s3 c3)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <map>
#include <string>
#include <algorithm>
#include <omp.h>
using namespace std; typedef vector<double> V; typedef complex<double> cd; map<string,string> kv; double g(const char*k,double d){return kv.count(k)?atof(kv[k].c_str()):d;}
int L,N,K,n,A; double t,C0,C1,D,Q,Cf,s1,st,c2,c3,c4,s3; int res; vector<int> nb,df,cls; V orb,tabP; double u[6]; double lam=0,eta=0;
// ---- copied from fn.cpp ------------------------------------------------------------------------------------------------------
double pot(const int*r){ const int dk=L==2?2:1; const double s3=(L==2?2:1)*::s3; static thread_local vector<int> o; static thread_local vector<int> ns; o.assign(N,0); ns.clear(); for(int i=0;i<A;i++)o[r[i]]++; double v=0;
  for(int i=0;i<A;i++)for(int j=i+1;j<A;j++)v+=tabP[df[r[i]*N+r[j]]];
  static thread_local vector<char> mk; mk.assign(N,0); for(int i=0;i<A;i++){int x=r[i];if(!mk[x]){mk[x]=1;ns.push_back(x);}for(int k=0;k<6;k++){int y=nb[6*x+k];if(!mk[y]){mk[y]=1;ns.push_back(y);}}}
  double ph=c2!=0?c3/c2:0; for(int x:ns){ int m=o[x]; if(m>=3)v+=D*m*(m-1)*(m-2)/6.; if(m==4)v+=Q; if(c2==0&&c3==0)continue; int w=0;for(int k=0;k<6;k+=dk)w+=o[nb[6*x+k]];
    if(res){v+=c2/(ph*ph)*(pow(1+ph,m)*pow(1+ph*s3,w)-1-ph*(m+s3*w));}
    else{ double e3=0,e4=0,b[5]={1.,(double)m,m*(m-1)/2.,m*(m-1)*(m-2)/6.,m==4?1.:0.},q[5]={1.,s3*w,s3*s3*w*(w-1)/2.,s3*s3*s3*w*(w-1.)*(w-2)/6.,pow(s3,4)*w*(w-1.)*(w-2)*(w-3)/24.}; for(int k=0;k<=3;k++)e3+=b[k]*q[3-k]; for(int k=0;k<=4;k++)e4+=b[k]*q[4-k]; v+=c3*e3+c4*e4; } }
  return v; }
V coef,lrho; int Ns; vector<double> orbT;
double trial(const int*r,double*rat){ static thread_local V cof,det,oth,M,sc; static thread_local vector<int> al; const int nk=K*Ns; cof.resize(4*n*n*nk);det.assign(4*nk,0);M.resize(n*n*nk);oth.resize(nk); double tot=0;
  al.resize(N);for(int a=0;a<N;a++)al[a]=a; if(Ns<N){ sc.assign(N,0.);for(int q=0;q<A;q++){const int*d=&df[r[q]*N];for(int a=0;a<N;a++)sc[a]+=lrho[d[a]];} nth_element(al.begin(),al.begin()+Ns,al.end(),[&](int a,int b){return sc[a]>sc[b]||(sc[a]==sc[b]&&a<b);}); }
  auto fill=[&](int x,int i,double*m){const int*d=&df[x*N];for(int q=0;q<Ns;q++){const double*o=&orbT[(size_t)d[al[q]]*K*n+i];double*mm=m+q*K;for(int k=0;k<K;k++)mm[k]=o[k*n];}};
  for(int s=0;s<4;s++){ for(int j=0;j<n;j++)for(int i=0;i<n;i++)fill(r[s*n+j],i,&M[(i*n+j)*nk]);
    double*c=&cof[s*n*n*nk],*d=&det[s*nk]; if(n==1){for(int a=0;a<nk;a++){c[a]=1;d[a]=M[a];}} else if(n==2){const double*m0=&M[0],*m1=&M[nk],*m2=&M[2*nk],*m3=&M[3*nk];for(int a=0;a<nk;a++){c[a]=m3[a];c[nk+a]=-m2[a];c[2*nk+a]=-m1[a];c[3*nk+a]=m0[a];d[a]=m0[a]*m3[a]-m1[a]*m2[a];}}
    else for(int i=0;i<3;i++)for(int j=0;j<3;j++){int i1=(i+1)%3,i2=(i+2)%3,j1=(j+1)%3,j2=(j+2)%3;const double*p=&M[(i1*3+j1)*nk],*q=&M[(i2*3+j2)*nk],*v=&M[(i1*3+j2)*nk],*w=&M[(i2*3+j1)*nk];double*o=c+(i*3+j)*nk;for(int a=0;a<nk;a++)o[a]=p[a]*q[a]-v[a]*w[a]; if(i==0){const double*m=&M[j*nk];for(int a=0;a<nk;a++)d[a]+=m[a]*o[a];}} }
  for(int q=0;q<Ns;q++)for(int k=0;k<K;k++){int a=q*K+k;tot+=coef[k]*det[a]*det[nk+a]*det[2*nk+a]*det[3*nk+a];} if(!rat)return tot;
  static thread_local V m; m.resize(nk); for(int s=0;s<4;s++){ const double*x=&det[((s+1)%4)*nk],*y=&det[((s+2)%4)*nk],*z=&det[((s+3)%4)*nk]; for(int q=0;q<Ns;q++)for(int k=0;k<K;k++){int a=q*K+k;oth[a]=coef[k]*x[a]*y[a]*z[a];}
    for(int j=0;j<n;j++)for(int k=0;k<6;k++){ int x2=nb[6*r[s*n+j]+k]; bool occ=false;for(int q=0;q<n;q++)occ|=r[s*n+q]==x2; double v=0; if(!occ)for(int i=0;i<n;i++){fill(x2,i,m.data());const double*c=&cof[(s*n*n+i*n+j)*nk];for(int a=0;a<nk;a++)v+=oth[a]*c[a]*m[a];} rat[(s*n+j)*6+k]=v/tot; } }
  return tot; }
double jas(const int*r,int i,int x2){ double e=0; for(int j=0;j<A;j++)if(j!=i)e+=u[cls[df[x2*N+r[j]]]]-u[cls[df[r[i]*N+r[j]]]]; return exp(e); }
double rad(const int*r){int s=0;for(int i=0;i<A;i++)for(int j=i+1;j<A;j++)s+=cls[df[r[i]*N+r[j]]+N];return s/(double)(A*A);}
// ---- new ---------------------------------------------------------------------------------------------------------------------
bool JAS=false; const int NG0=7,NP=4; const char*NAME[NG0]={"e","hop","v","w","u1","r2","w2"}; const char*PNAME[NP]={"jj","us","m1","j2"};
struct QV{int v[3];int c;}; vector<QV> qv; vector<int> nvc; int NC=0,NV=0,NQ=0;      // momentum vectors, their class, vectors per class
struct Loc{ double v,e,G; double q[96],dv[96],rate[96]; };
void ratios(const int*r,double*q){ trial(r,q); if(JAS)for(int i=0;i<A;i++)for(int k=0;k<6;k++)if(q[6*i+k]!=0)q[6*i+k]*=jas(r,i,nb[6*r[i]+k]); }
void local(const int*r,Loc&o){ static thread_local vector<int> y; y.assign(r,r+A); ratios(r,o.q); o.v=pot(r); double e=6*t*A+o.v; o.G=0;
  for(int i=0;i<A;i++)for(int k=0;k<6;k++){ int m=6*i+k; o.dv[m]=0; if(o.q[m]!=0){int old=y[i];y[i]=nb[6*old+k];o.dv[m]=pot(y.data())-o.v;y[i]=old;}
    double a=t*(1+eta-lam*o.dv[m]*o.dv[m]/24)*o.q[m]; e-=a; o.rate[m]=a>0?a:0; o.G+=o.rate[m]; } o.e=e; }
inline int coord(int x,int a){return a==0?x/(L*L):a==1?(x/L)%L:x%L;}
// estimators at r. out: NG0 common values, then NP values per momentum class. Jout: J of every momentum vector.
void measure(const int*r,const Loc&o,double*out,cd*Jout=0){ const int Z=2*n; const double q0=2*M_PI/L; for(int i=0;i<NQ;i++)out[i]=0;
  double hop=0,w=0,u1=0; for(int m=0;m<6*A;m++){hop+=o.q[m];w+=o.q[m]*o.dv[m]*o.dv[m];u1+=o.q[m]*o.dv[m];} w*=t/24; u1*=-t;
  out[0]=o.e;out[1]=hop;out[2]=o.v;out[3]=w;out[4]=u1;out[5]=rad(r);out[6]=w*w;
  for(int iv=0;iv<NV;iv++){ const QV&Q=qv[iv]; cd ph[16],J=0; for(int i=0;i<Z;i++){ph[i]=polar(1./Z,q0*(Q.v[0]*coord(r[i],0)+Q.v[1]*coord(r[i],1)+Q.v[2]*coord(r[i],2)));J+=ph[i];}
    cd sv=0,sj=0; double sn=0;                                      // sum q dV dJ, sum q dJ, sum q dV d|J|^2
    for(int i=0;i<Z;i++)for(int k=0;k<6;k++){ int m=6*i+k,a=k/2; if(o.q[m]==0||Q.v[a]==0)continue; cd d=ph[i]*(polar(1.,q0*Q.v[a]*(k%2?-1:1))-1.);
      sv+=o.q[m]*o.dv[m]*d; sj+=o.q[m]*d; sn+=o.q[m]*o.dv[m]*(norm(J+d)-norm(J)); }
    double*p=out+NG0+NP*Q.c; const double f=1./nvc[Q.c]; p[0]+=f*norm(J); p[1]+=f*t/2*sn; p[2]+=-f*t*real(conj(J)*sj); p[3]+=f*t*t/144*norm(sv); if(Jout)Jout[iv]=J; } }
void print_sums(const double*x){ for(int i=0;i<NG0;i++)printf(",\"%s\":%.10g",NAME[i],x[i]); for(int j=0;j<NP;j++){printf(",\"%s\":[",PNAME[j]);for(int c=0;c<NC;c++)printf("%s%.10g",c?",":"",x[NG0+NP*c+j]);printf("]");} }
int main(int c,char**av){ for(int i=1;i<c;i++){string s=av[i];auto p=s.find('=');kv[s.substr(0,p)]=s.substr(p+1);}
  L=g("L",8);N=L*L*L;n=g("n",3);A=4*n;t=g("t",10.5794);C0=g("C0",0);C1=g("C1",0);D=g("D",0);Q=g("Q",0);Cf=g("Cf",0);s1=g("s",0);st=g("st",0);c2=g("c2",0);c3=g("c3",0);c4=g("c4",0);s3=g("s3",st);res=g("res",0);
  lam=g("lam",0);eta=g("eta",0);
  { auto add=[&](int x,int y,int z,int c){qv.push_back({{x,y,z},c});}; int c=0; for(int m=1;m<=L/2;m++,c++){add(m,0,0,c);add(0,m,0,c);add(0,0,m,c);}
    add(1,1,0,c);add(1,-1,0,c);add(1,0,1,c);add(1,0,-1,c);add(0,1,1,c);add(0,1,-1,c);c++; add(1,1,1,c);add(1,1,-1,c);add(1,-1,1,c);add(-1,1,1,c);c++;
    NC=c;NV=qv.size();nvc.assign(NC,0);for(auto&q:qv)nvc[q.c]++;NQ=NG0+NP*NC; }
  u[0]=g("u0",0);u[1]=g("u1",0);u[2]=g("u2",0);u[3]=g("u3",0);u[4]=g("u4",0);u[5]=0; for(int k=0;k<5;k++)JAS|=u[k]!=0;
  int M=g("walkers",400); double beta=g("beta",.5),eqb=g("eqbeta",.2),db=g("dbeta",.005); int therm=g("therm",2000),vs=g("vmc",40);
  auto id=[&](int x,int y,int z){return (((x+L)%L)*L+(y+L)%L)*L+(z+L)%L;}; nb.resize(6*N);df.resize(N*N);cls.resize(2*N);
  for(int x=0;x<N;x++){int X=x/(L*L),Y=(x/L)%L,Z=x%L; int q[6]={id(X+1,Y,Z),id(X-1,Y,Z),id(X,Y+1,Z),id(X,Y-1,Z),id(X,Y,Z+1),id(X,Y,Z-1)};for(int k=0;k<6;k++)nb[6*x+k]=q[k];for(int y=0;y<N;y++)df[x*N+y]=id(X-y/(L*L),Y-(y/L)%L,Z-y%L);int d=0,p[3]={X,Y,Z};for(int k=0;k<3;k++){int m=min(p[k],L-p[k]);d+=m*m;}cls[x]=min(d,5);cls[x+N]=d;}
  auto tab=[&](double cc,double s){V f(N,0.),T(N,0.);f[0]=1;for(int k=0;k<6;k++)f[nb[k]]+=s;for(int a=0;a<N;a++)for(int m=0;m<N;m++)T[a]+=cc*f[m]*f[df[m*N+a]];return T;};
  tabP=tab(Cf,s1); if(!res){V T=tab(c2,st);for(int a=0;a<N;a++)tabP[a]+=T[a];} tabP[0]+=C0;for(int k=0;k<6;k++)tabP[nb[k]]+=C1;
  K=g("K",1);orb.resize(K*n*N);{FILE*f=fopen(kv["orb"].c_str(),"rb");if(!f||fread(orb.data(),8,K*n*N,f)!=(size_t)K*n*N){puts("orb");return 1;}fclose(f);}
  Ns=g("Ns",N); coef.assign(K,1.); if(kv.count("coef")){FILE*f=fopen(kv["coef"].c_str(),"rb");if(!f||fread(coef.data(),8,K,f)!=(size_t)K){puts("coef");return 1;}fclose(f);}
  orbT.resize((size_t)N*K*n);lrho.assign(N,0.);for(int x=0;x<N;x++){for(int k=0;k<K*n;k++){orbT[(size_t)x*K*n+k]=orb[k*N+x];lrho[x]+=orb[k*N+x]*orb[k*N+x]/K;}lrho[x]=log(lrho[x]+1e-7);}
  vector<mt19937_64> R; for(int i=0;i<M;i++)R.emplace_back(g("seed",1)*100003+i); vector<vector<int>> w(M,vector<int>(A));
  // variational stage: Metropolis on |psi_T|^2, vs measurements per walker, groups of walkers as blocks
  const int NG=min(M,20); V vsum((size_t)NG*(NQ+1),0.);
  #pragma omp parallel for schedule(dynamic,1)
  for(int m=0;m<M;m++){ auto&q=R[m]; uniform_real_distribution<double> ur; vector<int>&r=w[m]; V acc(NQ+1,0.);
    V cum(N);double s=0;for(int x=0;x<N;x++){for(int i=0;i<n;i++)s+=orb[i*N+x]*orb[i*N+x];cum[x]=s;} for(int sp=0;sp<4;sp++)for(;;){for(int j=0;j<n;j++)r[sp*n+j]=lower_bound(cum.begin(),cum.end(),ur(q)*s*0.999999)-cum.begin();bool ok=true;for(int i=0;i<n;i++)for(int j=0;j<i;j++)ok&=r[sp*n+i]!=r[sp*n+j];if(ok)break;}
    double psi=trial(r.data(),0); for(int k=0;k<therm+vs*A*2;k++){ int i=q()%A; int x2; if(q()%4==0)x2=(int)(q()%N); else x2=nb[6*r[i]+q()%6]; int o=r[i]; bool oc=false;int sp=i/n;for(int j=0;j<n;j++)oc|=r[sp*n+j]==x2;if(!oc){ double jj=jas(r.data(),i,x2); r[i]=x2; double p=trial(r.data(),0); double a=p/psi*jj; if(ur(q)<a*a)psi=p;else r[i]=o; }
      if(k>=therm&&(k-therm)%(2*A)==0){ Loc lo; V o2(NQ); local(r.data(),lo); measure(r.data(),lo,o2.data()); acc[0]+=1; for(int i2=0;i2<NQ;i2++)acc[1+i2]+=o2[i2]; } }
    #pragma omp critical
    for(int i=0;i<=NQ;i++)vsum[(size_t)(m%NG)*(NQ+1)+i]+=acc[i]; }
  for(int b=0;b<NG;b++){ printf("{\"kind\":\"vmc\",\"wt\":%.1f",vsum[(size_t)b*(NQ+1)]); print_sums(&vsum[(size_t)b*(NQ+1)+1]); puts("}"); } fflush(stdout);
  // fixed-node stage
  double ev=0,cn=0; for(int b=0;b<NG;b++){cn+=vsum[(size_t)b*(NQ+1)];ev+=vsum[(size_t)b*(NQ+1)+1];} double ET=g("ET",ev/max(cn,1.)-1),lnZ=0; int S=lround(beta/db),eq=lround(eqb/db);
  // history of every J and of r2 on every walker: gg[c][l][b] = sum wt Re J*(k - l) J(k - l - b), class average, is the Euclidean correlator at lag b
  // seen by the descendants l intervals later (l = 0: mixed, l large: pure). r2_lag[l] likewise.
  const int NF=3,fl[NF]={0,20,40},NB=13,bl[NB]={0,2,5,10,20,30,40,60,80,100,150,200,300},HL=341; struct Hist{ vector<cd> J; V r; Hist():J((size_t)NV*341),r(341,0.){} };
  vector<Hist> hs(M); mt19937_64 q0(77+g("seed",1)); V wt(M,1.); vector<V> ms(M,V(NQ,0.));
  for(int k=1;k<=S;k++){
    #pragma omp parallel for schedule(dynamic,1)
    for(int m=0;m<M;m++){ auto&q=R[m]; exponential_distribution<double> ex; uniform_real_distribution<double> ur; double T=0,lw=0; auto&r=w[m]; Loc lo; local(r.data(),lo);
      for(;;){ double d=lo.G>0?ex(q)/lo.G:2*db; if(T+d>=db){lw-=(db-T)*(lo.e-ET);break;} lw-=d*(lo.e-ET);T+=d; double z=ur(q)*lo.G;int i=0;while(i<6*A-1&&(z-=lo.rate[i])>0)i++; r[i/6]=nb[6*r[i/6]+i%6]; local(r.data(),lo);}
      wt[m]=exp(lw); measure(r.data(),lo,ms[m].data(),&hs[m].J[(size_t)NV*(k%HL)]); hs[m].r[k%HL]=ms[m][5]; }
    double sw=0,s2=0; V sum(NQ,0.),gg(NC*NF*NB,0.),fr(NF,0.); for(int m=0;m<M;m++){sw+=wt[m];s2+=wt[m]*wt[m];for(int i=0;i<NQ;i++)sum[i]+=wt[m]*ms[m][i];
      for(int l=0;l<NF;l++){ if(k<=fl[l])continue; int k1=(k-fl[l])%HL; fr[l]+=wt[m]*hs[m].r[k1];
        for(int b=0;b<NB;b++){ if(k<=fl[l]+bl[b])continue; int k2=(k-fl[l]-bl[b])%HL; const cd*j1=&hs[m].J[(size_t)NV*k1],*j2=&hs[m].J[(size_t)NV*k2];
          for(int iv=0;iv<NV;iv++)gg[(qv[iv].c*NF+l)*NB+b]+=wt[m]*real(conj(j1[iv])*j2[iv])/nvc[qv[iv].c]; } } }
    lnZ+=log(sw/M); printf("{\"kind\":\"fn\",\"k\":%d,\"beta\":%.5f,\"eq\":%d,\"wt\":%.8g,\"neff\":%.1f,\"lnZ\":%.6f",k,k*db,k>eq,sw,sw*sw/s2,lnZ-ET*k*db);
    print_sums(sum.data());
    printf(",\"gg\":["); for(int i=0;i<NC*NF*NB;i++)printf("%s%.8g",i?",":"",gg[i]); printf("],\"r2_lag\":["); for(int l=0;l<NF;l++)printf("%s%.10g",l?",":"",fr[l]); puts("]}");
    uniform_real_distribution<double> ur; double uu=ur(q0),acc=0;vector<int> ct(M,0);int j=0;for(int m=0;m<M;m++){acc+=wt[m]/sw*M;while(j<M&&j+uu<acc){ct[m]++;j++;}} vector<int> fr2;for(int m=0;m<M;m++)if(!ct[m])fr2.push_back(m);int f=0;for(int m=0;m<M;m++)while(ct[m]>1&&f<(int)fr2.size()){int d=fr2[f++];w[d]=w[m];hs[d]=hs[m];ct[m]--;} }
  printf("{\"kind\":\"end\",\"A\":%d,\"L\":%d,\"walkers\":%d,\"beta\":%g,\"eqbeta\":%g,\"dbeta\":%g,\"lam\":%g,\"eta\":%g,\"K\":%d,\"Ns\":%d,\"forward\":[0,20,40],\"lags\":[0,2,5,10,20,30,40,60,80,100,150,200,300],\"classes\":[",A,L,M,beta,eqb,db,lam,eta,K,Ns);
  { int last=-1,first=1; for(auto&q:qv)if(q.c!=last){printf("%s[%d,%d,%d]",first?"":",",q.v[0],q.v[1],q.v[2]);last=q.c;first=0;} printf("],\"vectors\":["); for(int c2=0;c2<NC;c2++)printf("%s%d",c2?",":"",nvc[c2]); puts("]}"); } }
