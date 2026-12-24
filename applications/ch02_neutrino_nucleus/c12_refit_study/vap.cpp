// Energy and gradient of |T> = sum_k sum_a T_a |Phi_k>, K determinants (same n orbitals for four species) projected on
// total momentum zero. Orbitals are free and unnormalized, thus every coefficient is positive (fourth powers).
// Shared library for vap.py. E = N/D, gradient with respect to all orbitals.
#include <vector>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <omp.h>
using namespace std; typedef vector<double> V;
static double invn(int n,const double*A,double*B){ double M[4][8];double d=1;for(int i=0;i<n;i++)for(int j=0;j<n;j++){M[i][j]=A[i*n+j];M[i][n+j]=i==j;}
  for(int c=0;c<n;c++){int p=c;for(int r=c;r<n;r++)if(fabs(M[r][c])>fabs(M[p][c]))p=r;if(M[p][c]==0)return 0;if(p!=c){for(int j=0;j<2*n;j++)swap(M[p][j],M[c][j]);d=-d;}d*=M[c][c];double q=1/M[c][c];for(int j=0;j<2*n;j++)M[c][j]*=q;for(int r=0;r<n;r++)if(r!=c){double f=M[r][c];for(int j=0;j<2*n;j++)M[r][j]-=f*M[c][j];}}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)B[i*n+j]=M[i][n+j];return d;}
// If hk is not null, the K x K kernels <Phi_k|H P0|Phi_l> and <Phi_k|P0|Phi_l> (sums over translations) are also returned.
// Smeared terms: sum_n [c2/2 :rt^2: + c3/6 :rt3^3: + c4/24 :rt3^4:], rt = rho + s sum_nn rho', rt3 with s3, through the n x n matrices
// A_ij(n) = sum_x f(n-x) phi_i(x) wh_j(x) (Wick theorem for four identical species).
static double dens(int n,const double*A,double c2,double c3,double c4,double*B){ double A2[16],A3[16]; double m1=0,m2=0,m3=0,m4=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){double r=0;for(int k=0;k<n;k++)r+=A[i*n+k]*A[k*n+j];A2[i*n+j]=r;} for(int i=0;i<n;i++)for(int j=0;j<n;j++){double r=0;for(int k=0;k<n;k++)r+=A2[i*n+k]*A[k*n+j];A3[i*n+j]=r;}
  for(int i=0;i<n;i++){m1+=A[i*n+i];m2+=A2[i*n+i];m3+=A3[i*n+i];for(int k=0;k<n;k++)m4+=A3[i*n+k]*A[k*n+i];}
  double b1=c2*16*m1+c3/6*(192*m1*m1-48*m2)+c4/24*(1024*m1*m1*m1-768*m1*m2+128*m3), b2=-2*c2-c3*8*m1+c4/24*(-384*m1*m1+96*m2), b3=c3*8/6+c4/24*128*m1, b4=-c4;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)B[i*n+j]=b1*(i==j)+2*b2*A[j*n+i]+3*b3*A2[j*n+i]+4*b4*A3[j*n+i];
  return c2/2*(16*m1*m1-4*m2)+c3/6*(64*m1*m1*m1-48*m1*m2+8*m3)+c4/24*(256*m1*m1*m1*m1-384*m1*m1*m2+48*m2*m2+128*m1*m3-24*m4); }
// Resummed form (res != 0): -lam sum_n [:exp(phi rt): - 1 - phi rt], phi = c3/c2, lam = -c2/phi^2. Expectation det(1 + phi A)^4.
static double densres(int n,const double*A,double c2,double phi,double*B){ double lam=-c2/(phi*phi),M[16],I[16],tr=0; for(int i=0;i<n;i++)for(int j=0;j<n;j++)M[i*n+j]=(i==j)+phi*A[i*n+j]; for(int i=0;i<n;i++)tr+=A[i*n+i];
  double d=invn(n,M,I),d4=d*d*d*d; for(int i=0;i<n;i++)for(int j=0;j<n;j++)B[i*n+j]=-lam*4*phi*(d4*I[j*n+i]-(i==j)); return -lam*(d4-1-4*phi*tr); }
extern "C" double vap(int L,int n,int K,double t,const double*U,double D,double Q,const double*phi,double*grad,double*norm,double*hk,double*sk,double s,double c2,double c3,double c4,double s3,int res,int rows){ const int K1=rows>0?rows:K; // rows > 0: only the first rows determinants on the left
  int N=L*L*L; vector<int> df(N*N),disp; for(int x=0;x<N;x++)for(int y=0;y<N;y++){int a=(x/(L*L)-y/(L*L)+L)%L,b=((x/L)%L-(y/L)%L+L)%L,c=(x%L-y%L+L)%L;df[x*N+y]=(a*L+b)*L+c;}
  vector<int> nb(6*N);{int e[6]={L*L,(L-1)*L*L,L,(L-1)*L,1,L-1};for(int x=0;x<N;x++)for(int k=0;k<6;k++)nb[6*x+k]=df[x*N+e[k]];}
  for(int a=0;a<N;a++)if(fabs(U[a])>1e-12)disp.push_back(a); int nd=disp.size(); vector<int> sh(N*nd);for(int x=0;x<N;x++)for(int d=0;d<nd;d++)sh[x*nd+d]=df[x*N+disp[d]];
  double NN=0,DD=0; V gN(K*n*N,0.),gD(K*n*N,0.);
  #pragma omp parallel reduction(+:NN,DD)
  { V a1(K*n*N,0.),a2(K*n*N,0.),w(n*N),wh(n*N),hw(n*N),q(N);
    #pragma omp for schedule(dynamic,16) collapse(3)
    for(int k=0;k<K1;k++)for(int l=0;l<K;l++)for(int a=0;a<N;a++){ const double*f=phi+k*n*N; for(int j=0;j<n;j++)for(int x=0;x<N;x++)w[j*N+x]=phi[(l*n+j)*N+df[x*N+a]];
      double M[16],B[16];for(int i=0;i<n;i++)for(int j=0;j<n;j++){double r=0;for(int x=0;x<N;x++)r+=f[i*N+x]*w[j*N+x];M[i*n+j]=r;} double S=invn(n,M,B);S*=S;S*=S;if(S<1e-9)continue; DD+=S; if(sk){
        #pragma omp atomic
        sk[k*K+l]+=S; }
      for(int i=0;i<n;i++)for(int x=0;x<N;x++){double r=0;for(int j=0;j<n;j++)r+=w[j*N+x]*B[j*n+i];wh[i*N+x]=r;}
      for(int x=0;x<N;x++){double r=0;for(int i=0;i<n;i++)r+=wh[i*N+x]*f[i*N+x];q[x]=r;}
      double e=0; for(int y=0;y<N;y++){ double pot=0; double ex[4]={0,0,0,0}; for(int d=0;d<nd;d++){int x=sh[y*nd+d];double u=U[disp[d]];pot+=4*u*q[x];double g=0;for(int i=0;i<n;i++)g+=wh[i*N+y]*f[i*N+x];for(int i=0;i<n;i++)ex[i]+=u*g*wh[i*N+x];}
        double z=q[y],p3=3*D*z*z+Q*z*z*z; e+=2*pot*z+4*D*z*z*z+Q*z*z*z*z; for(int i=0;i<n;i++){double kk=6*wh[i*N+y];for(int m=0;m<6;m++)kk-=wh[i*N+nb[6*y+m]]; kk*=t; e+=4*kk*f[i*N+y]-2*ex[i]*f[i*N+y]; hw[i*N+y]=kk+(pot+p3)*wh[i*N+y]-ex[i]; } }
      if(c2!=0||c3!=0||c4!=0){ V AA(n*n*N),BB(n*n*N); for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int x=0;x<N;x++)q[x]=f[i*N+x]*wh[j*N+x],AA[x*n*n+i*n+j]=q[x];
        V AS(n*n*N); for(int pass=0;pass<(res?1:2);pass++){ double sm=pass?s3:s,d2=pass?0:c2,d3=pass?c3:0,d4=pass?c4:0; if(d2==0&&d3==0&&d4==0)continue;
        for(int x=0;x<N;x++)for(int m=0;m<n*n;m++){double r=0;for(int g=0;g<6;g++)r+=AA[nb[6*x+g]*n*n+m];AS[x*n*n+m]=AA[x*n*n+m]+sm*r;}
        for(int x=0;x<N;x++)e+=res?densres(n,&AS[x*n*n],c2,c3/c2,&BB[x*n*n]):dens(n,&AS[x*n*n],d2,d3,d4,&BB[x*n*n]);
        for(int y=0;y<N;y++)for(int i=0;i<n;i++){double r=0;for(int j=0;j<n;j++){double b=0;for(int g=0;g<6;g++)b+=BB[nb[6*y+g]*n*n+i*n+j];r+=wh[j*N+y]*(BB[y*n*n+i*n+j]+sm*b);}hw[i*N+y]+=0.25*r;} } }
      NN+=S*e; if(hk){
        #pragma omp atomic
        hk[k*K+l]+=S*e; }
      for(int i=0;i<n;i++){ double c[4];for(int j=0;j<n;j++){double r=0;for(int y=0;y<N;y++)r+=f[j*N+y]*hw[i*N+y];c[j]=r;} double*g1=&a1[(k*n+i)*N],*g2=&a2[(k*n+i)*N];
        for(int z=0;z<N;z++){double r=hw[i*N+z];for(int j=0;j<n;j++)r-=wh[j*N+z]*c[j]; g1[z]+=4*S*(r+e*wh[i*N+z]);g2[z]+=4*S*wh[i*N+z];} } }
    #pragma omp critical
    for(int i=0;i<K*n*N;i++){gN[i]+=a1[i];gD[i]+=a2[i];} }
  double E=NN/DD; for(int i=0;i<K*n*N;i++)grad[i]=2*(gN[i]-E*gD[i])/DD; *norm=DD; return E; }
