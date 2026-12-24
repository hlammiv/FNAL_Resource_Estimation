// Exact ground state of four distinguishable species (4He, SU(4) contact model) at zero total momentum on L^3.
// psi(r1,r2,r3) = amplitude relative to particle 4. Two-pass Lanczos, three vectors in memory.
// Usage: ed4 L C D niter out.bin   (writes float32 psi, normalized) ; prints energy, residual, occupancy weights.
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
double vsite(int n){ return C*n*(n-1)/2. + D3*n*(n-1)*(n-2)/6.; }
double pot(int a,int b,int c){   // particle 4 at origin site 0
  int s[4]={a,b,c,0}, e2=0,e3=0;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){ if(s[i]==s[j]) {e2++; for(int k=j+1;k<4;k++) if(s[k]==s[i]) e3++;} }
  return C*e2 + D3*e3; }
void mv(const R*v,R*y){
  #pragma omp parallel for schedule(static)
  for(ll a=0;a<N;a++) for(ll b=0;b<N;b++){
    R*o=y+(a*N+b)*N; const R*in=v+(a*N+b)*N;
    const R*q[18]; for(int k=0;k<6;k++){ q[k]=v+((ll)nb[6*a+k]*N+b)*N; q[6+k]=v+(a*N+nb[6*b+k])*N; q[12+k]=v+((ll)nb[6*a+k]*N+nb[6*b+k])*N; }
    for(ll c=0;c<N;c++){
      R s=0; for(int k=0;k<12;k++) s+=q[k][c];
      for(int k=0;k<6;k++) s+=in[nb[6*c+k]]+q[12+k][nb[6*c+k]];
      o[c]=24*t*in[c]-t*s; }
    // potential, only where two coincide
    if(a==b||a==0||b==0) for(ll c=0;c<N;c++) o[c]+=pot(a,b,c)*in[c];
    else { o[0]+=C*in[0]; o[a]+=C*in[a]; o[b]+=C*in[b]; } } }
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
  L=atoi(v[1]);C=atof(v[2]);D3=atof(v[3]);int nit=atoi(v[4]); N=L*L*L; ll M=N*N*N;
  nb.resize(6*N); for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++){ int s=(x*L+y)*L+z; int p[3]={x,y,z};
    for(int k=0;k<6;k++){int q[3]={p[0],p[1],p[2]}; q[k/2]=(q[k/2]+(k%2?1:L-1))%L; nb[6*s+k]=(q[0]*L+q[1])*L+q[2];}}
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
      if(!pass&&j%5==4){ vector<double>bb(be.begin(),be.end()-1); double e=tri(al,bb,u); fprintf(stderr,"it %d E %.8f resid %.2e\n",j+1,e,bn*fabs(u.back())); if(bn*fabs(u.back())<1e-6){E=e;break;} E=e; } }
    if(!pass){ vector<double>bb(be.begin(),be.end()-1); E=tri(al,bb,u);} }
  #pragma omp parallel for
  for(ll i=0;i<M;i++)x[i]=g[i];
  double s=1/sqrt(dot(x,x,M));
  #pragma omp parallel for
  for(ll i=0;i<M;i++){x[i]*=s;g[i]=x[i];}
  mv(x,w); double e=dot(x,w,M), r2=dot(w,w,M)-e*e;
  double pv=0,p2=0,p3=0,p4=0,p22=0,ov=0;
  #pragma omp parallel for reduction(+:pv,p2,p3,p4,p22,ov)
  for(ll a=0;a<N;a++)for(ll b=0;b<N;b++)for(ll k=0;k<N;k++){ double q=x[(a*N+b)*N+k]; ov+=q; q*=q; int S[4]={(int)a,(int)b,(int)k,0}; int e2=0,e3=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(S[i]==S[j]){e2++;for(int l=j+1;l<4;l++)if(S[l]==S[i])e3++;}
    pv+=q*(C*e2+D3*e3); if(e2==1)p2+=q; if(e2==2)p22+=q; if(e2==3)p3+=q; if(e2==6)p4+=q; }
  printf("{\"L\":%d,\"C\":%.8f,\"D\":%.8f,\"E0\":%.8f,\"residual\":%.2e,\"V\":%.6f,\"P_one_pair\":%.6f,\"P_two_pairs\":%.6f,\"P_triple\":%.6f,\"P_quad\":%.6f,\"overlap2_uniform\":%.6f,\"lanczos_steps\":%d}\n",L,C,D3,e,sqrt(max(0.,r2)),pv,p2,p22,p3,p4,ov*ov/M,(int)al.size());
  if(c>5){FILE*f=fopen(v[5],"wb");fwrite(g,4,M,f);fclose(f);} }
