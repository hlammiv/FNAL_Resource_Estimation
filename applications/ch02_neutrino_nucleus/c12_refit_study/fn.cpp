// Fixed-node Green's function Monte Carlo in continuous imaginary time for A = 4n on L^3, any position-diagonal interaction.
// Trial: exp(sum_pairs u(d^2)) * sum_k sum_a prod_species det[phi^k_i(r_j - a)] (momentum zero), K determinants from vap.py.
// H = K + V with V from: C0, C1, D, Q (on site, nearest neighbor), Cf, s (smeared pairs), and st, c2, s3, c3, c4 (smeared),
// res = 1 for the resummed form of afmc.cpp. The fixed-node energy is an upper bound for this H (ten Haaf et al. construction).
// With u = 0 the walkers start from |trial|^2 and lnZ(beta) gives the overlap of the determinant with the fixed-node ground state.
// Usage: fn key=value ... (L n K coef Ns t orb u0 u1 u2 u3 u4 walkers beta eqbeta dbeta therm seed out vmc)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <map>
#include <string>
#include <algorithm>
#include <omp.h>
using namespace std; typedef vector<double> V; map<string,string> kv; double g(const char*k,double d){return kv.count(k)?atof(kv[k].c_str()):d;}
int L,N,K,n,A; double t,C0,C1,D,Q,Cf,s1,st,c2,c3,c4,s3; int res; vector<int> nb,df,cls; V orb,tabP; double u[6];
double pot(const int*r){ const int dk=L==2?2:1; const double s3=(L==2?2:1)*::s3; static thread_local vector<int> o; static thread_local vector<int> ns; o.assign(N,0); ns.clear(); for(int i=0;i<A;i++)o[r[i]]++; double v=0;
  for(int i=0;i<A;i++)for(int j=i+1;j<A;j++)v+=tabP[df[r[i]*N+r[j]]];
  static thread_local vector<char> mk; mk.assign(N,0); for(int i=0;i<A;i++){int x=r[i];if(!mk[x]){mk[x]=1;ns.push_back(x);}for(int k=0;k<6;k++){int y=nb[6*x+k];if(!mk[y]){mk[y]=1;ns.push_back(y);}}}
  double ph=c2!=0?c3/c2:0; for(int x:ns){ int m=o[x]; if(m>=3)v+=D*m*(m-1)*(m-2)/6.; if(m==4)v+=Q; if(c2==0&&c3==0)continue; int w=0;for(int k=0;k<6;k+=dk)w+=o[nb[6*x+k]];
    if(res){v+=c2/(ph*ph)*(pow(1+ph,m)*pow(1+ph*s3,w)-1-ph*(m+s3*w));}
    else{ double e3=0,e4=0,b[5]={1.,(double)m,m*(m-1)/2.,m*(m-1)*(m-2)/6.,m==4?1.:0.},q[5]={1.,s3*w,s3*s3*w*(w-1)/2.,s3*s3*s3*w*(w-1.)*(w-2)/6.,pow(s3,4)*w*(w-1.)*(w-2)*(w-3)/24.}; for(int k=0;k<=3;k++)e3+=b[k]*q[3-k]; for(int k=0;k<=4;k++)e4+=b[k]*q[4-k]; v+=c3*e3+c4*e4; } }
  return v; }
struct Wk{ vector<int> r; };
// value of the trial (without J) and ratios for all moves. Ns < N keeps the Ns translations with the largest mean-density score.
V coef,lrho; int Ns; vector<double> orbT; // orbT[x*(K*n)+k*n+i]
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
double eloc(const int*r,double*rate){ double rat[96]; trial(r,rat); double e=6*t*A+pot(r); bool J=false;for(int k=0;k<5;k++)J|=u[k]!=0; for(int i=0;i<A;i++)for(int k=0;k<6;k++){double q=rat[6*i+k];if(J&&q!=0)q*=jas(r,i,nb[6*r[i]+k]);e-=t*q;rate[6*i+k]=q>0?t*q:0;} return e; }
double rad(const int*r){int s=0;for(int i=0;i<A;i++)for(int j=i+1;j<A;j++)s+=cls[df[r[i]*N+r[j]]+N];return s/(double)(A*A);}
int main(int c,char**av){ for(int i=1;i<c;i++){string s=av[i];auto p=s.find('=');kv[s.substr(0,p)]=s.substr(p+1);}
  L=g("L",8);N=L*L*L;n=g("n",3);A=4*n;t=g("t",10.5794);C0=g("C0",0);C1=g("C1",0);D=g("D",0);Q=g("Q",0);Cf=g("Cf",0);s1=g("s",0);st=g("st",0);c2=g("c2",0);c3=g("c3",0);c4=g("c4",0);s3=g("s3",st);res=g("res",0);
  u[0]=g("u0",0);u[1]=g("u1",0);u[2]=g("u2",0);u[3]=g("u3",0);u[4]=g("u4",0);u[5]=0; int M=g("walkers",400); double beta=g("beta",.5),eqb=g("eqbeta",.2),db=g("dbeta",.005); int therm=g("therm",2000),vs=g("vmc",40);
  auto id=[&](int x,int y,int z){return (((x+L)%L)*L+(y+L)%L)*L+(z+L)%L;}; nb.resize(6*N);df.resize(N*N);cls.resize(2*N);
  for(int x=0;x<N;x++){int X=x/(L*L),Y=(x/L)%L,Z=x%L; int q[6]={id(X+1,Y,Z),id(X-1,Y,Z),id(X,Y+1,Z),id(X,Y-1,Z),id(X,Y,Z+1),id(X,Y,Z-1)};for(int k=0;k<6;k++)nb[6*x+k]=q[k];for(int y=0;y<N;y++)df[x*N+y]=id(X-y/(L*L),Y-(y/L)%L,Z-y%L);int d=0,p[3]={X,Y,Z};for(int k=0;k<3;k++){int m=min(p[k],L-p[k]);d+=m*m;}cls[x]=min(d,5);cls[x+N]=d;}
  auto tab=[&](double cc,double s){V f(N,0.),T(N,0.);f[0]=1;for(int k=0;k<6;k++)f[nb[k]]+=s;for(int a=0;a<N;a++)for(int m=0;m<N;m++)T[a]+=cc*f[m]*f[df[m*N+a]];return T;};
  tabP=tab(Cf,s1); if(!res){V T=tab(c2,st);for(int a=0;a<N;a++)tabP[a]+=T[a];} tabP[0]+=C0;for(int k=0;k<6;k++)tabP[nb[k]]+=C1;
  K=g("K",1);orb.resize(K*n*N);{FILE*f=fopen(kv["orb"].c_str(),"rb");if(!f||fread(orb.data(),8,K*n*N,f)!=(size_t)K*n*N){puts("orb");return 1;}fclose(f);}
  Ns=g("Ns",N); coef.assign(K,1.); if(kv.count("coef")){FILE*f=fopen(kv["coef"].c_str(),"rb");if(!f||fread(coef.data(),8,K,f)!=(size_t)K){puts("coef");return 1;}fclose(f);}
  orbT.resize((size_t)N*K*n);lrho.assign(N,0.);for(int x=0;x<N;x++){for(int k=0;k<K*n;k++){orbT[(size_t)x*K*n+k]=orb[k*N+x];lrho[x]+=orb[k*N+x]*orb[k*N+x]/K;}lrho[x]=log(lrho[x]+1e-7);}
  int nt=omp_get_max_threads(); vector<mt19937_64> R; for(int i=0;i<M;i++)R.emplace_back(g("seed",1)*100003+i); vector<Wk> w(M); V Ev(M,0.),E2(M,0.); double rv=0; (void)nt;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:rv)
  for(int m=0;m<M;m++){ auto&q=R[m]; uniform_real_distribution<double> ur; vector<int> r(A); // start: sample one-species density approximately, then Metropolis
    V cum(N);double s=0;for(int x=0;x<N;x++){for(int i=0;i<n;i++)s+=orb[i*N+x]*orb[i*N+x];cum[x]=s;} for(int sp=0;sp<4;sp++)for(;;){for(int j=0;j<n;j++)r[sp*n+j]=lower_bound(cum.begin(),cum.end(),ur(q)*s*0.999999)-cum.begin();bool ok=true;for(int i=0;i<n;i++)for(int j=0;j<i;j++)ok&=r[sp*n+i]!=r[sp*n+j];if(ok)break;}
    double psi=trial(r.data(),0); double rate[96]; for(int k=0;k<therm+vs*A*2;k++){ int i=q()%A; int x2; if(q()%4==0)x2=(int)(q()%N); else x2=nb[6*r[i]+q()%6]; int o=r[i]; bool oc=false;int sp=i/n;for(int j=0;j<n;j++)oc|=r[sp*n+j]==x2;if(!oc){ double jj=jas(r.data(),i,x2); r[i]=x2; double p=trial(r.data(),0); double a=p/psi*jj; if(ur(q)<a*a)psi=p;else r[i]=o; }
      if(k>=therm&&(k-therm)%(2*A)==0){double e=eloc(r.data(),rate);Ev[m]+=e/vs;E2[m]+=e*e/vs;rv+=rad(r.data())/vs/M;} } w[m].r=r; }
  double ev=0,e2=0,e2m=0;for(int m=0;m<M;m++){ev+=Ev[m]/M;e2+=E2[m]/M;e2m+=Ev[m]*Ev[m]/M;} printf("{\"E_vmc\":%.5f,\"err_vmc\":%.5f,\"sigma_loc\":%.3f,\"r2_vmc\":%.4f",ev,sqrt((e2m-ev*ev)/M),sqrt(e2-ev*ev),rv);
  double ET=ev-1,lnZ=0; int S=lround(beta/db),eq=lround(eqb/db); V Es,Rs; FILE*tr=kv.count("out")?fopen(kv["out"].c_str(),"w"):0; mt19937_64 q0(77+g("seed",1)); V wt(M,1.),Eb(M),rr(M);
  for(int k=1;k<=S;k++){
    #pragma omp parallel for schedule(dynamic,1)
    for(int m=0;m<M;m++){ auto&q=R[m]; exponential_distribution<double> ex; uniform_real_distribution<double> ur; double T=0,lw=0,rate[96]; auto&r=w[m].r; double e=eloc(r.data(),rate),ei=0; for(;;){ double G=0;for(int i=0;i<6*A;i++)G+=rate[i]; double d=ex(q)/G; if(T+d>=db){lw-=(db-T)*(e-ET);ei+=(db-T)*e;break;} lw-=d*(e-ET);ei+=d*e;T+=d; double z=ur(q)*G;int i=0;while(i<6*A-1&&(z-=rate[i])>0)i++; r[i/6]=nb[6*r[i/6]+i%6]; e=eloc(r.data(),rate);} wt[m]=exp(lw);Eb[m]=e;rr[m]=rad(r.data()); }
    double sw=0,se=0,sr=0,s2=0;for(int m=0;m<M;m++){sw+=wt[m];se+=wt[m]*Eb[m];sr+=wt[m]*rr[m];s2+=wt[m]*wt[m];} lnZ+=log(sw/M)-0; if(tr)fprintf(tr,"%.5f %.5f %.6f %.1f %.4f\n",k*db,se/sw,lnZ-ET*k*db,sw*sw/s2,sr/sw); if(k>eq){Es.push_back(se/sw);Rs.push_back(sr/sw);}
    uniform_real_distribution<double> ur; double uu=ur(q0),acc=0;vector<int> ct(M,0);int j=0;for(int m=0;m<M;m++){acc+=wt[m]/sw*M;while(j<M&&j+uu<acc){ct[m]++;j++;}} vector<int> fr;for(int m=0;m<M;m++)if(!ct[m])fr.push_back(m);int f=0;for(int m=0;m<M;m++)while(ct[m]>1&&f<(int)fr.size()){w[fr[f++]].r=w[m].r;ct[m]--;} }
  double m=0,e=0,rm=0;for(double x:Es)m+=x/Es.size();for(double x:Rs)rm+=x/Rs.size(); int nb2=min<int>(15,Es.size()/2),l=nb2?Es.size()/nb2:1;for(int b=0;b<nb2;b++){double r=0;for(int i=0;i<l;i++)r+=Es[b*l+i]/l;e+=(r-m)*(r-m);} e=nb2>1?sqrt(e/nb2/(nb2-1)):0;
  printf(",\"A\":%d,\"L\":%d,\"walkers\":%d,\"beta\":%g,\"eqbeta\":%g,\"E_FN\":%.5f,\"err\":%.5f,\"r2_mixed\":%.4f}\n",A,L,M,beta,eqb,m,e,rm); }
