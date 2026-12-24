// Exact 4He (four distinguishable species) at zero total momentum on L^3 with a pair potential from a smeared density.
// V = (C/2) sum_n :rt(n)^2: + C1 (nearest-neighbor pairs) + D (on-site triples) + Q (on-site quadruples),
// rt(n) = rho(n) + s sum_nn rho(n'). s = C1 = Q = 0 is the on-site model of stage 1.
// Adapted from ../c12_2033_study/ed4.cpp.
// psi(r1,r2,r3) = amplitude relative to particle 4. Two-pass Lanczos, three vectors in memory.
// Usage: ed4s L t C s C1 D Q niter [out.bin]   (writes float32 psi, normalized) ; prints energy, residual, occupancy weights.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
using namespace std;
typedef double R; typedef long long ll;
int L; ll N; double t = 10.5794, C, D3;
vector<int> nb;            // nb[6*s+k]
double S1,C1,Q4; vector<double> U; vector<double> Ud; // U[site], Ud[a*N+b]=U[a-b]
double pot(int a,int b,int c){   // particle 4 at site 0
  int tr=(a==b&&b==c)+(a==b&&b==0)+(a==c&&c==0)+(b==c&&c==0);
  return U[a]+U[b]+U[c]+Ud[(ll)a*N+b]+Ud[(ll)a*N+c]+Ud[(ll)b*N+c]+D3*tr+((a==0&&b==0&&c==0)?Q4:0); }
void mv(const R*v,R*y){
  #pragma omp parallel for schedule(static)
  for(ll a=0;a<N;a++) for(ll b=0;b<N;b++){
    R*o=y+(a*N+b)*N; const R*in=v+(a*N+b)*N;
    const R*q[18]; for(int k=0;k<6;k++){ q[k]=v+((ll)nb[6*a+k]*N+b)*N; q[6+k]=v+(a*N+nb[6*b+k])*N; q[12+k]=v+((ll)nb[6*a+k]*N+nb[6*b+k])*N; }
    for(ll c=0;c<N;c++){
      R s=0; for(int k=0;k<12;k++) s+=q[k][c];
      for(int k=0;k<6;k++) s+=in[nb[6*c+k]]+q[12+k][nb[6*c+k]];
      o[c]=24*t*in[c]-t*s; }
    { const double u0=U[a]+U[b]+Ud[a*N+b]; const double*da=&Ud[a*N],*db=&Ud[b*N];
      for(ll c=0;c<N;c++) o[c]+=(u0+U[c]+da[c]+db[c])*in[c];
      if(D3!=0){ if(a==b) o[a]+=D3*in[a]; if(a==0) o[0]+=D3*in[0]; if(b==0) o[0]+=D3*in[0]; if(a==b&&b==0) for(ll c=0;c<N;c++) o[c]+=D3*in[c]; }
      if(a==0&&b==0) o[0]+=Q4*in[0]; } } }
R dot(const R*x,const R*y,ll n){ R s=0;
  #pragma omp parallel for reduction(+:s)
  for(ll i=0;i<n;i++) s+=x[i]*y[i]; return s; }
// lowest eigenpair of symmetric tridiagonal by bisection + inverse recursion
double tri(const vector<double>&a,const vector<double>&b,vector<double>&u){
  int n=a.size(); double lo=1e300,hi=-1e300; for(int i=0;i<n;i++){ double r=(i?fabs(b[i-1]):0)+(i<n-1?fabs(b[i]):0); lo=min(lo,a[i]-r); hi=max(hi,a[i]+r);}
  for(int it=0;it<200;it++){ double m=(lo+hi)/2; int cnt=0; double d=1; for(int i=0;i<n;i++){ d=a[i]-m-(i?b[i-1]*b[i-1]/d:0); if(d==0)d=1e-300; if(d<0)cnt++; } if(cnt>=1)hi=m; else lo=m; }
  double e=(lo+hi)/2; u.assign(n,1.0);
  for(int it=0;it<6;it++){ // inverse iteration, shifted slightly
    double sh=e-1e-9*max(1.0,fabs(e)); vector<double> d(n),y(u); d[0]=a[0]-sh; for(int i=1;i<n;i++){ double m=b[i-1]/d[i-1]; d[i]=a[i]-sh-m*b[i-1]; y[i]-=m*y[i-1]; }
    u[n-1]=y[n-1]/d[n-1]; for(int i=n-2;i>=0;i--) u[i]=(y[i]-b[i]*u[i+1])/d[i];
    double s=0; for(double x:u)s+=x*x; s=sqrt(s); for(double&x:u)x/=s; }
  return e; }
int main(int c,char**v){
  L=atoi(v[1]);t=atof(v[2]);C=atof(v[3]);S1=atof(v[4]);C1=atof(v[5]);D3=atof(v[6]);Q4=atof(v[7]);int nit=atoi(v[8]); N=L*L*L; ll M=N*N*N;
  nb.resize(6*N); for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++){ int s=(x*L+y)*L+z; int p[3]={x,y,z};
    for(int k=0;k<6;k++){int q[3]={p[0],p[1],p[2]}; q[k/2]=(q[k/2]+(k%2?1:L-1))%L; nb[6*s+k]=(q[0]*L+q[1])*L+q[2];}}
  { vector<double> f(N,0.0); f[0]=1; for(int k=0;k<6;k++) f[nb[k]]+=S1; U.assign(N,0); Ud.resize(N*N);
    auto sub=[&](int a,int b){int A[3]={a/(L*L),(a/L)%L,a%L},B[3]={b/(L*L),(b/L)%L,b%L}; int d[3]; for(int k=0;k<3;k++)d[k]=(A[k]-B[k]+L)%L; return (d[0]*L+d[1])*L+d[2];};
    for(int a=0;a<N;a++)for(int n=0;n<N;n++) U[a]+=C*f[n]*f[sub(n,a)];
    for(int k=0;k<6;k++) U[nb[k]]+=C1;
    for(int a=0;a<N;a++)for(int b=0;b<N;b++) Ud[a*N+b]=U[sub(a,b)]; }
  R*x=(R*)malloc(M*8),*p=(R*)malloc(M*8),*w=(R*)malloc(M*8); float*g=(float*)malloc(M*4);
  vector<double> al,be,u; double E=0;
  auto init=[&](){ vector<double> f(N); for(int a=0;a<N;a++){ int q[3]={a/(L*L),(a/L)%L,a%L}; double r=0; for(int k=0;k<3;k++){int d=min(q[k],L-q[k]);r+=d*d;} f[a]=exp(-0.7*sqrt(r)); }
    vector<int> diff(N*N); for(int a=0;a<N;a++)for(int b=0;b<N;b++){int A[3]={a/(L*L),(a/L)%L,a%L},B[3]={b/(L*L),(b/L)%L,b%L}; int d[3]; for(int k=0;k<3;k++)d[k]=(A[k]-B[k]+L)%L; diff[a*N+b]=(d[0]*L+d[1])*L+d[2];}
    #pragma omp parallel for
    for(ll a=0;a<N;a++)for(ll b=0;b<N;b++)for(ll k=0;k<N;k++) x[(a*N+b)*N+k]=f[a]*f[b]*f[k]*f[diff[a*N+b]]*f[diff[a*N+k]]*f[diff[b*N+k]];
    double s=1/sqrt(dot(x,x,M));
    #pragma omp parallel for
    for(ll i=0;i<M;i++){x[i]*=s;p[i]=0;} };
  for(int pass=0;pass<2;pass++){
    init(); double b=0;
    if(pass){
      #pragma omp parallel for
      for(ll i=0;i<M;i++) g[i]=0; }
    int n=pass?(int)al.size():nit;
    for(int j=0;j<n;j++){
      if(pass){ float uj=u[j];
        #pragma omp parallel for
        for(ll i=0;i<M;i++) g[i]+=uj*x[i]; if(j==n-1)break; }
      mv(x,w); double a=pass?al[j]:dot(x,w,M);
      #pragma omp parallel for
      for(ll i=0;i<M;i++) w[i]-=a*x[i]+b*p[i];
      double bn=pass?be[j]:sqrt(dot(w,w,M)); if(!pass){al.push_back(a);be.push_back(bn);}
      #pragma omp parallel for
      for(ll i=0;i<M;i++) w[i]/=bn;
      R*tmp=p;p=x;x=w;w=tmp;b=bn;
      if(!pass&&j%5==4){ vector<double>bb(be.begin(),be.end()-1); double e=tri(al,bb,u); fprintf(stderr,"it %d E %.8f resid %.2e\n",j+1,e,bn*fabs(u.back())); if(bn*fabs(u.back())<1e-4){E=e;break;} E=e; } }
    if(!pass){ vector<double>bb(be.begin(),be.end()-1); E=tri(al,bb,u);} }
  #pragma omp parallel for
  for(ll i=0;i<M;i++)x[i]=g[i];
  double s=1/sqrt(dot(x,x,M));
  #pragma omp parallel for
  for(ll i=0;i<M;i++){x[i]*=s;g[i]=x[i];}
  mv(x,w); double e=dot(x,w,M), r2=dot(w,w,M)-e*e;
  vector<double> UF(N,0.),UN(N,0.); { double c0=C; if(c0!=0) for(int a=0;a<N;a++) UF[a]=U[a]/C; for(int k=0;k<6;k++){ UF[nb[k]]-=C1/C; UN[nb[k]]+=1; } }
  auto sb=[&](int a,int b){int A[3]={a/(L*L),(a/L)%L,a%L},B[3]={b/(L*L),(b/L)%L,b%L}; int d[3]; for(int k=0;k<3;k++)d[k]=(A[k]-B[k]+L)%L; return (d[0]*L+d[1])*L+d[2];};
  vector<int> sd(N*N); for(int a=0;a<N;a++)for(int b=0;b<N;b++) sd[a*N+b]=sb(a,b);
  double ef=0,en=0,et=0; double pv=0,p2=0,p3=0,p4=0,p22=0,ov=0;
  #pragma omp parallel for reduction(+:pv,p2,p3,p4,p22,ov,ef,en,et)
  for(ll a=0;a<N;a++)for(ll b=0;b<N;b++)for(ll k=0;k<N;k++){ double q=x[(a*N+b)*N+k]; ov+=q; q*=q; int S[4]={(int)a,(int)b,(int)k,0}; int e2=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(S[i]==S[j])e2++;
    pv+=q*pot(a,b,k); { int x1=sd[a*N+b],x2=sd[a*N+k],x3=sd[b*N+k]; ef+=q*(UF[a]+UF[b]+UF[k]+UF[x1]+UF[x2]+UF[x3]); en+=q*(UN[a]+UN[b]+UN[k]+UN[x1]+UN[x2]+UN[x3]); et+=q*((a==b&&b==k)+(a==b&&b==0)+(a==k&&k==0)+(b==k&&k==0)); } if(e2==1)p2+=q; if(e2==2)p22+=q; if(e2==3)p3+=q; if(e2==6)p4+=q; }
  printf("{\"L\":%d,\"t\":%.6f,\"s\":%.6f,\"C\":%.8f,\"C1\":%.8f,\"D\":%.8f,\"Q\":%.8f,\"E0\":%.8f,\"residual\":%.2e,\"V\":%.6f,\"dE_dC\":%.8f,\"dE_dC1\":%.8f,\"dE_dD\":%.8f,\"P_one_pair\":%.6f,\"P_two_pairs\":%.6f,\"P_triple\":%.6f,\"P_quad\":%.6f,\"overlap2_uniform\":%.6f,\"lanczos_steps\":%d}\n",L,t,S1,C,C1,D3,Q4,e,sqrt(max(0.,r2)),pv,ef,en,et,p2,p22,p3,p4,ov*ov/M,(int)al.size());
  if(c>9){FILE*f=fopen(v[9],"wb");fwrite(g,4,M,f);fclose(f);} }
