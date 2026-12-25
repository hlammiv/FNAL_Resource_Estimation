// Kernels between one determinant x (three or two orbitals, same for four species) and M groups of G determinants each:
//   S_l = sum_g sum_a <x|T_a|y_lg>,  H_l = sum_g sum_a <x|H T_a|y_lg>,  and their gradients with respect to x.
// With the 48 cubic images of a determinant as one group this is the zero-momentum, cubic-scalar (A1) kernel.
// H = K + sum_n [c2/2 :rt^2: + c3/6 :rt3^3:], rt = rho + s sum_nn rho', rt3 with s3. Used by mix.py.
#include <vector>
#include <cmath>
#include <cstring>
#include <omp.h>
using namespace std; typedef vector<double> V;
static int L=0,N,LL; static V Cr,Ci; static vector<int> df,nb;
static void setup(int l){ if(L==l)return; L=l;LL=L*L;N=L*L*L; Cr.resize(LL);Ci.resize(LL); for(int i=0;i<L;i++)for(int j=0;j<L;j++){double p=2*M_PI*((i*j)%L)/L;Cr[i*L+j]=cos(p);Ci[i*L+j]=-sin(p);}
  df.resize(N*N);nb.resize(6*N); for(int x=0;x<N;x++)for(int y=0;y<N;y++){int a=(x/LL-y/LL+L)%L,b=((x/L)%L-(y/L)%L+L)%L,c=(x%L-y%L+L)%L;df[x*N+y]=(a*L+b)*L+c;}
  int e[6]={LL,(L-1)*LL,L,(L-1)*L,1,L-1};for(int x=0;x<N;x++)for(int k=0;k<6;k++)nb[6*x+k]=df[x*N+e[k]]; }
static void fft(double*re,double*im,int sg){ double a[1000],b[1000]; for(int ax=0;ax<3;ax++){ // transform the first axis, then rotate the axes
    for(int k=0;k<L;k++){ double r[100],q[100]; for(int v=0;v<LL;v++)r[v]=q[v]=0; for(int j=0;j<L;j++){double c=Cr[k*L+j],s=sg*Ci[k*L+j];const double*x=re+j*LL,*y=im+j*LL;for(int v=0;v<LL;v++){r[v]+=c*x[v]-s*y[v];q[v]+=c*y[v]+s*x[v];}} for(int v=0;v<LL;v++){a[v*L+k]=r[v];b[v*L+k]=q[v];} }
    memcpy(re,a,N*8);memcpy(im,b,N*8); } }
static double invn(int n,const double*A,double*B){ if(n==1){B[0]=1/A[0];return A[0];} if(n==2){double d=A[0]*A[3]-A[1]*A[2];B[0]=A[3]/d;B[1]=-A[1]/d;B[2]=-A[2]/d;B[3]=A[0]/d;return d;}
  double c0=A[4]*A[8]-A[5]*A[7],c1=A[5]*A[6]-A[3]*A[8],c2=A[3]*A[7]-A[4]*A[6],d=A[0]*c0+A[1]*c1+A[2]*c2; B[0]=c0/d;B[3]=c1/d;B[6]=c2/d;B[1]=(A[2]*A[7]-A[1]*A[8])/d;B[4]=(A[0]*A[8]-A[2]*A[6])/d;B[7]=(A[1]*A[6]-A[0]*A[7])/d;B[2]=(A[1]*A[5]-A[2]*A[4])/d;B[5]=(A[2]*A[3]-A[0]*A[5])/d;B[8]=(A[0]*A[4]-A[1]*A[3])/d;return d; }
extern "C" void transform(int l,int cnt,const double*x,double*xh){ setup(l);
  #pragma omp parallel for
  for(int i=0;i<cnt;i++){double*r=xh+2*(size_t)i*N;memcpy(r,x+(size_t)i*N,N*8);memset(r+N,0,N*8);fft(r,r+N,1);} }
extern "C" void kern(int l,int n,double t,double s,double s3,double c2,double c3,const double*x,int M,int G,const double*Y,const double*Yh,double*H,double*S,double*gH,double*gS,double cut,int grad){
  setup(l); V xh(2*n*N); transform(l,n,x,xh.data()); int nN=n*N;
  #pragma omp parallel
  { V O(n*n*N),w(nN),wh(nN),hw(nN),AA(n*n*N),A2(n*n*N),A3(n*n*N),B2(n*n*N),B3(n*n*N),h1(M,0.),s1(M,0.),g1,g2; if(grad){g1.assign((size_t)M*nN,0.);g2.assign((size_t)M*nN,0.);} vector<double> re(N),im(N); V cc(n*n*N);
    #pragma omp for schedule(dynamic,8)
    for(int lg=0;lg<M*G;lg++){ int m=lg/G; const double*y=Y+(size_t)lg*nN,*yh=Yh+2*(size_t)lg*nN;
      for(int q=0;q<n*n;q+=2){ bool two=q+1<n*n; int i=q/n,j=q%n,i2=(q+1)/n,j2=(q+1)%n; const double*a=&xh[2*i*N],*b=yh+2*j*N,*c=&xh[2*(two?i2:0)*N],*d=yh+2*(two?j2:0)*N;
        for(int k=0;k<N;k++){double r=a[k]*b[k]+a[N+k]*b[N+k],z=a[N+k]*b[k]-a[k]*b[N+k];if(two){double r2=c[k]*d[k]+c[N+k]*d[N+k],z2=c[N+k]*d[k]-c[k]*d[N+k];re[k]=r-z2;im[k]=z+r2;}else{re[k]=r;im[k]=z;}}
        fft(re.data(),im.data(),-1); for(int k=0;k<N;k++){O[k*n*n+q]=re[k]/N;if(two)O[k*n*n+q+1]=im[k]/N;} }
      for(int a=0;a<N;a++){ double B[9]; double D=invn(n,&O[a*n*n],B); double SS=D*D;SS*=SS; if(!(SS>cut))continue; s1[m]+=SS;
        for(int j=0;j<n;j++){const double*yy=y+j*N;double*ww=&w[j*N];for(int z=0;z<N;z++)ww[z]=yy[df[z*N+a]];}
        for(int i=0;i<n;i++){double*q=&wh[i*N];for(int z=0;z<N;z++)q[z]=0;for(int j=0;j<n;j++){double b=B[j*n+i];const double*ww=&w[j*N];for(int z=0;z<N;z++)q[z]+=b*ww[z];}}
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){double*q=&AA[(i*n+j)*N];const double*f=x+i*N,*u=&wh[j*N];for(int z=0;z<N;z++)q[z]=f[z]*u[z]; double*p2=&A2[(i*n+j)*N],*p3=&A3[(i*n+j)*N]; for(int z=0;z<N;z++){const int*k=&nb[6*z];double r=q[k[0]]+q[k[1]]+q[k[2]]+q[k[3]]+q[k[4]]+q[k[5]];p2[z]=q[z]+s*r;p3[z]=q[z]+s3*r;}}
        double e=0; for(int z=0;z<N;z++){ double P[9],Q[9],m1=0,m2=0; for(int k=0;k<n*n;k++){P[k]=A2[k*N+z];Q[k]=A3[k*N+z];} for(int i=0;i<n;i++){m1+=P[i*n+i];for(int j=0;j<n;j++)m2+=P[i*n+j]*P[j*n+i];}
          e+=c2/2*(16*m1*m1-4*m2); double b1=c2*16*m1; for(int i=0;i<n;i++)for(int j=0;j<n;j++)B2[(i*n+j)*N+z]=b1*(i==j)-4*c2*P[j*n+i];
          double q1=0,q2=0,q3=0,R[9];for(int i=0;i<n;i++)for(int j=0;j<n;j++){double r=0;for(int k=0;k<n;k++)r+=Q[i*n+k]*Q[k*n+j];R[i*n+j]=r;} for(int i=0;i<n;i++){q1+=Q[i*n+i];q2+=R[i*n+i];for(int j=0;j<n;j++)q3+=R[i*n+j]*Q[j*n+i];}
          e+=c3/6*(64*q1*q1*q1-48*q1*q2+8*q3); double d1=c3/6*(192*q1*q1-48*q2),d2=-c3*16*q1,d3=c3*4; for(int i=0;i<n;i++)for(int j=0;j<n;j++)B3[(i*n+j)*N+z]=d1*(i==j)+d2*Q[j*n+i]+d3*R[j*n+i]; }
        for(int i=0;i<n;i++){const double*u=&wh[i*N],*f=x+i*N;double*o=&hw[i*N];for(int z=0;z<N;z++){const int*k=&nb[6*z];double r=t*(6*u[z]-(u[k[0]]+u[k[1]]+u[k[2]]+u[k[3]]+u[k[4]]+u[k[5]]));o[z]=r;e+=4*r*f[z];}}
        h1[m]+=SS*e; if(!grad)continue;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){const double*p=&B2[(i*n+j)*N],*q=&B3[(i*n+j)*N],*u=&wh[j*N];double*o=&hw[i*N];for(int z=0;z<N;z++){const int*k=&nb[6*z];double r=p[z]+q[z]+s*(p[k[0]]+p[k[1]]+p[k[2]]+p[k[3]]+p[k[4]]+p[k[5]])+s3*(q[k[0]]+q[k[1]]+q[k[2]]+q[k[3]]+q[k[4]]+q[k[5]]);o[z]+=0.25*r*u[z];}}
        for(int i=0;i<n;i++){double*a1=&g1[(size_t)m*nN+i*N],*a2=&g2[(size_t)m*nN+i*N];const double*o=&hw[i*N],*u=&wh[i*N];for(int z=0;z<N;z++){a1[z]+=4*SS*(o[z]+e*u[z]);a2[z]+=4*SS*u[z];}
          for(int j=0;j<n;j++){const double*f=x+j*N,*v=&wh[j*N];double r=0;for(int z=0;z<N;z++)r+=f[z]*o[z];r*=4*SS;for(int z=0;z<N;z++)a1[z]-=r*v[z];}} } }
    #pragma omp critical
    { for(int m=0;m<M;m++){H[m]+=h1[m];S[m]+=s1[m];} if(grad)for(size_t i=0;i<(size_t)M*nN;i++){gH[i]+=g1[i];gS[i]+=g2[i];} } } }
