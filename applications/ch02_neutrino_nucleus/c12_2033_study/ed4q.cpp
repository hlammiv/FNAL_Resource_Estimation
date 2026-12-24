// Lowest energy of the SU(4) four-body system at total momentum (2 pi/L)(qx,qy,qz) (single precision, one Lanczos pass).
// Usage: ed4q L C D niter qx qy qz
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
using namespace std; typedef complex<float> Z; typedef long long ll;
int L; ll N; double t=10.5794,C,D3; vector<int> nb; Z ph[6];
double pot(int a,int b,int c){int s[4]={a,b,c,0},e2=0,e3=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(s[i]==s[j]){e2++;for(int k=j+1;k<4;k++)if(s[k]==s[i])e3++;}return C*e2+D3*e3;}
int main(int c,char**v){ L=atoi(v[1]);C=atof(v[2]);D3=atof(v[3]);int nit=atoi(v[4]);int Q[3]={atoi(v[5]),atoi(v[6]),atoi(v[7])};N=L*L*L;ll M=N*N*N;
  nb.resize(6*N); vector<double> f(N); vector<Z> pw(N);
  for(int s=0;s<N;s++){int p[3]={s/(L*L),(s/L)%L,s%L};double r=0,a=0;for(int k=0;k<3;k++){int d=min(p[k],L-p[k]);r+=d*d;a+=Q[k]*p[k]*2*M_PI/L;}f[s]=exp(-0.7*sqrt(r));pw[s]=Z(cos(a),sin(a));
    for(int k=0;k<6;k++){int q[3]={p[0],p[1],p[2]};q[k/2]=(q[k/2]+(k%2?1:L-1))%L;nb[6*s+k]=(q[0]*L+q[1])*L+q[2];}}
  for(int k=0;k<6;k++){double a=-(k%2?1:-1)*Q[k/2]*2*M_PI/L;ph[k]=Z(cos(a),sin(a));}
  Z*x=(Z*)malloc(M*8),*p=(Z*)malloc(M*8),*w=(Z*)malloc(M*8); vector<int> df(N*N); for(int a=0;a<N;a++)for(int b=0;b<N;b++){int d[3]={(a/(L*L)-b/(L*L)+L)%L,((a/L)%L-(b/L)%L+L)%L,(a%L-b%L+L)%L};df[a*N+b]=(d[0]*L+d[1])*L+d[2];}
  double nn=0;
  #pragma omp parallel for reduction(+:nn)
  for(ll a=0;a<N;a++)for(ll b=0;b<N;b++)for(ll k=0;k<N;k++){Z y=(float)(f[a]*f[b]*f[k]*f[df[a*N+b]]*f[df[a*N+k]]*f[df[b*N+k]])*(1.f+pw[a]+pw[b]+pw[k]);x[(a*N+b)*N+k]=y;p[(a*N+b)*N+k]=0;nn+=norm(y);}
  float s=1/sqrt(nn);
  #pragma omp parallel for
  for(ll i=0;i<M;i++)x[i]*=s;
  vector<double> al,be; double b=0,E=0,old=0;
  for(int j=0;j<nit;j++){ double a=0;
    #pragma omp parallel for reduction(+:a)
    for(ll A=0;A<N;A++)for(ll B=0;B<N;B++){Z*o=w+(A*N+B)*N;const Z*in=x+(A*N+B)*N;const Z*q[18];for(int k=0;k<6;k++){q[k]=x+((ll)nb[6*A+k]*N+B)*N;q[6+k]=x+(A*N+nb[6*B+k])*N;q[12+k]=x+((ll)nb[6*A+k]*N+nb[6*B+k])*N;}
      double l=0;for(ll k=0;k<N;k++){Z u=0;for(int m=0;m<12;m++)u+=q[m][k];for(int m=0;m<6;m++)u+=in[nb[6*k+m]]+ph[m]*q[12+m][nb[6*k+m]];double pt=(A==B||A==0||B==0||k==0||k==A||k==B)?pot(A,B,k):0;o[k]=(float)(24*t+pt)*in[k]-(float)t*u;l+=real(conj(in[k])*o[k]);}a+=l;}
    double r=0;
    #pragma omp parallel for reduction(+:r)
    for(ll i=0;i<M;i++){w[i]-=(float)a*x[i]+(float)b*p[i];r+=norm(w[i]);}
    double bn=sqrt(r);al.push_back(a);be.push_back(bn);float ib=1/bn;
    #pragma omp parallel for
    for(ll i=0;i<M;i++)w[i]*=ib;
    Z*tmp=p;p=x;x=w;w=tmp;b=bn;
    double lo=-500,hi=500;for(int it=0;it<100;it++){double m=(lo+hi)/2,d=1;int cnt=0;for(size_t i=0;i<al.size();i++){d=al[i]-m-(i?be[i-1]*be[i-1]/d:0);if(d<0)cnt++;}if(cnt)hi=m;else lo=m;}E=lo;if(fabs(E-old)<2e-6&&j>10)break;old=E;}
  printf("{\"L\":%d,\"q\":[%d,%d,%d],\"E\":%.5f,\"steps\":%d}\n",L,Q[0],Q[1],Q[2],E,(int)al.size()); }
