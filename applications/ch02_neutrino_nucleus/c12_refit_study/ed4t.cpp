// Exact 4He (four distinguishable species) at zero total momentum on L^3 with a pair potential from a smeared density.
// V = sum_n [C/2 :rt^2: + D/6 :rt3^3: + Q/24 :rt3^4:], rt(n) = rho(n) + s sum_nn rho(n'), rt3 the same with s3 (family C).
// Adapted from ../c12_2033_study/ed4.cpp.
// psi(r1,r2,r3) = amplitude relative to particle 4. Two-pass Lanczos, three vectors in memory.
// Usage: ed4t L t C s D Q niter s3 [out.bin]   (writes float32 psi, normalized) ; prints energy, residual, occupancy weights.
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
double S1,S3,Q4; vector<double> f0,f3; vector<int> sub; // f0[n]; sub[a*N+b]=a-b
// potential for fixed (a,b) as a function of c, particle 4 at site 0
void row(int a,int b,double c2,double c3,double c4,double*p){ double cst=0; for(int c=0;c<N;c++)p[c]=0; int seen[21],m=0;
  int ctr[3]={0,a,b}; for(int q=0;q<3;q++)for(int k=0;k<7;k++){ int n=k<6?nb[6*ctr[q]+k]:ctr[q]; bool d=false; for(int i=0;i<m;i++)d|=seen[i]==n; if(!d)seen[m++]=n; }
  for(int i=0;i<m;i++){ int n=seen[i],na=sub[(ll)n*N+a],nz=sub[(ll)n*N+b]; double x=f0[n],y=f0[na],z=f0[nz]; cst+=c2*(x*y+x*z+y*z); double w=c2*(x+y+z);
    p[n]+=w*f0[0]; for(int k=0;k<6;k++) p[nb[6*n+k]]+=w*S1;
    if(c3!=0||c4!=0){ x=f3[n];y=f3[na];z=f3[nz]; cst+=c3*x*y*z; w=c3*(x*y+x*z+y*z)+c4*x*y*z; p[n]+=w*f3[0]; for(int k=0;k<6;k++) p[nb[6*n+k]]+=w*S3; } }
  for(int c=0;c<N;c++)p[c]+=cst; }
void mv(const R*v,R*y){
  #pragma omp parallel for schedule(static)
  for(ll a=0;a<N;a++) for(ll b=0;b<N;b++){
    R*o=y+(a*N+b)*N; const R*in=v+(a*N+b)*N;
    const R*q[18]; for(int k=0;k<6;k++){ q[k]=v+((ll)nb[6*a+k]*N+b)*N; q[6+k]=v+(a*N+nb[6*b+k])*N; q[12+k]=v+((ll)nb[6*a+k]*N+nb[6*b+k])*N; }
    for(ll c=0;c<N;c++){
      R s=0; for(int k=0;k<12;k++) s+=q[k][c];
      for(int k=0;k<6;k++) s+=in[nb[6*c+k]]+q[12+k][nb[6*c+k]];
      o[c]=24*t*in[c]-t*s; }
    { double pr[4096]; row(a,b,C,D3,Q4,pr); for(ll c=0;c<N;c++) o[c]+=pr[c]*in[c]; } } }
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
  L=atoi(v[1]);t=atof(v[2]);C=atof(v[3]);S1=atof(v[4]);D3=atof(v[5]);Q4=atof(v[6]);int nit=atoi(v[7]);S3=c>8?atof(v[8]):S1; N=L*L*L; ll M=N*N*N;
  nb.resize(6*N); for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++){ int s=(x*L+y)*L+z; int p[3]={x,y,z};
    for(int k=0;k<6;k++){int q[3]={p[0],p[1],p[2]}; q[k/2]=(q[k/2]+(k%2?1:L-1))%L; nb[6*s+k]=(q[0]*L+q[1])*L+q[2];}}
  f0.assign(N,0.); f0[0]=1; for(int k=0;k<6;k++) f0[nb[k]]+=S1; f3.assign(N,0.); f3[0]=1; for(int k=0;k<6;k++) f3[nb[k]]+=S3; sub.resize(N*N);
  for(int a=0;a<N;a++)for(int b=0;b<N;b++){int A[3]={a/(L*L),(a/L)%L,a%L},B[3]={b/(L*L),(b/L)%L,b%L}; int d[3]; for(int k=0;k<3;k++)d[k]=(A[k]-B[k]+L)%L; sub[a*N+b]=(d[0]*L+d[1])*L+d[2];}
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
  double ec=0,ed=0,eq=0,p4=0,ov=0,r2p=0;
  #pragma omp parallel for reduction(+:ec,ed,eq,p4,ov,r2p)
  for(ll a=0;a<N;a++)for(ll b=0;b<N;b++){ double p1[4096],p2[4096],p3[4096]; row(a,b,1,0,0,p1);row(a,b,0,1,0,p2);row(a,b,0,0,1,p3);
    auto d2=[&](int u){int r=0,q[3]={u/(L*L),(u/L)%L,u%L};for(int k=0;k<3;k++){int d=min(q[k],L-q[k]);r+=d*d;}return r;};
    double dab=d2(a)+d2(b)+d2(sub[a*N+b]);
    for(ll k=0;k<N;k++){ double q=x[(a*N+b)*N+k]; ov+=q; q*=q; ec+=q*p1[k]; ed+=q*p2[k]; eq+=q*p3[k]; if(a==0&&b==0&&k==0)p4+=q; r2p+=q*(dab+d2(k)+d2(sub[a*N+k])+d2(sub[b*N+k]))/16.; } }
  printf("{\"L\":%d,\"t\":%.6f,\"s\":%.6f,\"s3\":%.6f,\"C\":%.8f,\"D\":%.8f,\"Q\":%.8f,\"E0\":%.8f,\"residual\":%.2e,\"dE_dC\":%.8f,\"dE_dD\":%.8f,\"dE_dQ\":%.8f,\"P_quad\":%.6f,\"r2_lattice_units\":%.6f,\"overlap2_uniform\":%.6f,\"lanczos_steps\":%d}\n",L,t,S1,S3,C,D3,Q4,e,sqrt(max(0.,r2)),ec,ed,eq,p4,r2p,ov*ov/M,(int)al.size());
  if(c>9){FILE*f=fopen(v[9],"wb");fwrite(g,4,M,f);fclose(f);} }
