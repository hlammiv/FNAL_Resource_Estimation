// Sign-problem-free auxiliary-field projection for A = 4n nucleons with SU(4) symmetry on L^3 (n orbitals, same for four species).
// H = K + (Cf/2) sum :rt^2: + C0 (on-site pairs) + C1 (nearest-neighbor pairs) + D (on-site triples) + Q (on-site quadruples),
// rt = rho + s sum_nn rho'. Needs Cf <= 0, C1 <= 0, Cs = C0 + 6|C1| <= 0 and, when D != 0, Q <= -D^2/|Cs| (checked at run time).
// Family C (st, c2, c3): V = -lam sum_n [:exp(phi rt): - 1 - phi rt], rt = rho + st sum_nn rho', phi = c3/c2 < 0, lam = -c2/phi^2.
// Expanded, it has pair coupling c2, triple coupling c3, and every k-body coupling c2 phi^(k-2). Its propagator is an exact average
// over Poisson counts k_n of mean lam dt: prod_x prod_n (1 + phi f(n-x))^k_n, positive.
// On-site part: exact three-valued field with positive weights that matches occupancies 0..4. Cf and C1: Gaussian fields.
// Step: exp(-dt V) exp(-dt K), importance function = sum over all translations of det^4 >= 0, thus no sign and no phase.
// Reported E_mix is the mixed energy of the symmetric product formula, error O(dt^2) plus population bias.
// Usage: afmc key=value ... (L t Cf s C0 C1 D Q n orb=file(float64 n*N) dt walkers beta eqbeta meas seed out dump)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <random>
#include <map>
#include <string>
#include <algorithm>
#include <cstring>
#include <omp.h>
using namespace std; typedef complex<double> cd; typedef vector<double> V;
map<string,string> kv; double g(const char*k,double d){return kv.count(k)?atof(kv[k].c_str()):d;}
int L,N,n; double t,Cf,s1,C0,C1,D,Q,dt,st3,c2,c3,c4; vector<int> nb; vector<cd> F1,B1; V U; vector<int> diff;
void dft(cd*a,const vector<cd>&M,cd*w){ int S[3]={L*L,L,1}; for(int ax=0;ax<3;ax++){ int st=S[ax]; for(int b=0;b<N;b++){ if((b/st)%L) continue;
    for(int i=0;i<L;i++){ double re=0,im=0; for(int j=0;j<L;j++){ cd z=M[i*L+j],y=a[b+j*st]; re+=z.real()*y.real()-z.imag()*y.imag(); im+=z.real()*y.imag()+z.imag()*y.real(); } w[i]=cd(re,im);} for(int i=0;i<L;i++)a[b+i*st]=w[i]; } } }
void fwd(cd*a){cd w[32];dft(a,F1,w);} void bwd(cd*a){cd w[32];dft(a,B1,w);}   // bwd is unnormalized inverse divided by N at use
void kin(double*a,const V&M){ int S[3]={L*L,L,1}; double w[32]; for(int ax=0;ax<3;ax++){int st=S[ax]; for(int b=0;b<N;b++){ if((b/st)%L)continue; for(int i=0;i<L;i++){double r=0;for(int j=0;j<L;j++)r+=M[i*L+j]*a[b+j*st];w[i]=r;} for(int i=0;i<L;i++)a[b+i*st]=w[i];}} }
V kmat(double tau){ V M(L*L); for(int i=0;i<L;i++)for(int j=0;j<L;j++){double r=0;for(int k=0;k<L;k++)r+=cos(2*M_PI*k*(i-j)/L)*exp(-tau*2*t*(1-cos(2*M_PI*k/L)));M[i*L+j]=r/L;} return M; }
double inv(const double*A,double*B){ // n<=4, returns det
  double M[4][8]; double d=1; for(int i=0;i<n;i++)for(int j=0;j<n;j++){M[i][j]=A[i*n+j];M[i][n+j]=i==j;}
  for(int c=0;c<n;c++){int p=c;for(int r=c;r<n;r++)if(fabs(M[r][c])>fabs(M[p][c]))p=r; if(M[p][c]==0)return 0; if(p!=c){for(int j=0;j<2*n;j++)swap(M[p][j],M[c][j]);d=-d;} d*=M[c][c]; double q=1/M[c][c];for(int j=0;j<2*n;j++)M[c][j]*=q; for(int r=0;r<n;r++)if(r!=c){double f=M[r][c];for(int j=0;j<2*n;j++)M[r][j]-=f*M[c][j];}}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)B[i*n+j]=M[i][n+j]; return d; }
struct Trial{ V o; vector<vector<cd>> fh; void set(const V&x){ o=x; fh.assign(n,vector<cd>(N)); for(int i=0;i<n;i++){for(int x1=0;x1<N;x1++)fh[i][x1]=x[i*N+x1]; fwd(fh[i].data());} } };
// overlaps O_a(i,j) = sum_x phi_i(x-a) w_j(x) for all a; returns sum_a det^4 ; optional density field nd(x) (one species) and p_a, inverses
double ovl(const Trial&T,const double*w,V&Oa,V*pa,V*Ia,double*nd){
  static thread_local vector<cd> wh,tmp; wh.resize(n*N);tmp.resize(N); Oa.resize(N*n*n);
  for(int j=0;j<n;j++){for(int x=0;x<N;x++)wh[j*N+x]=w[j*N+x];fwd(&wh[j*N]);}
  int c=0; vector<pair<int,int>> ij; for(int i=0;i<n;i++)for(int j=0;j<n;j++)ij.push_back({i,j});
  for(c=0;c<(int)ij.size();c+=2){ auto p=ij[c]; bool two=c+1<(int)ij.size(); auto q=two?ij[c+1]:p; const cd*f1=T.fh[p.first].data(),*w1=&wh[p.second*N],*f2=T.fh[q.first].data(),*w2=&wh[q.second*N];
    for(int k=0;k<N;k++){ cd z=conj(f1[k])*w1[k]; if(two) z+=cd(0,1)*(conj(f2[k])*w2[k]); tmp[k]=z; } bwd(tmp.data());
    for(int a=0;a<N;a++){ Oa[a*n*n+p.first*n+p.second]=tmp[a].real()/N; if(two)Oa[a*n*n+q.first*n+q.second]=tmp[a].imag()/N; } }
  V I(nd||Ia?N*n*n:0),P(N); double tot=0,B[16]; for(int a=0;a<N;a++){ double d=inv(&Oa[a*n*n],B); d*=d; P[a]=d*d; tot+=P[a]; if(I.size())memcpy(&I[a*n*n],B,n*n*8); }
  if(nd){ // nd(x)=sum_a p_a sum_ij phi_i(x-a) [O_a^-1]_{ji} w_j(x)
    for(int x=0;x<N;x++)nd[x]=0; vector<cd> acc(n*N,0.);
    for(c=0;c<(int)ij.size();c+=2){ auto p=ij[c]; bool two=c+1<(int)ij.size(); auto q=two?ij[c+1]:p;
      for(int a=0;a<N;a++) tmp[a]=cd(P[a]/tot*I[a*n*n+p.second*n+p.first], two?P[a]/tot*I[a*n*n+q.second*n+q.first]:0.); fwd(tmp.data());
      for(int k=0;k<N;k++){ int x=k/(L*L),y=(k/L)%L,z=k%L; int m=(((L-x)%L)*L+(L-y)%L)*L+(L-z)%L; cd u=tmp[k],v=conj(tmp[m]); cd f=0.5*(u+v),h=cd(0,-0.5)*(u-v);
        acc[p.second*N+k]+=f*T.fh[p.first][k]; if(two)acc[q.second*N+k]+=h*T.fh[q.first][k]; } }
    for(int j=0;j<n;j++){bwd(&acc[j*N]);for(int x=0;x<N;x++)nd[x]+=acc[j*N+x].real()/N*w[j*N+x];} }
  if(pa)*pa=P; if(Ia)*Ia=I; return tot; }
double dens(const double*A){ double M[16],I[16],tr=0,ph=c3/c2,lam=-c2/(ph*ph); for(int i=0;i<n;i++){tr+=A[i*n+i];for(int j=0;j<n;j++)M[i*n+j]=(i==j)+ph*A[i*n+j];}
  double d=inv(M,I);d*=d;d*=d; return -lam*(d-1-4*ph*tr); }
vector<int> disp; // sites with U != 0
void eloc(const Trial&T,const double*w,double&o,double&e,double&v,double&w2){ V Oa,P,I; o=ovl(T,w,Oa,&P,&I,0); e=0;v=0;w2=0; V Kw(n*N); for(int j=0;j<n;j++)for(int x=0;x<N;x++){double r=6*w[j*N+x];for(int k=0;k<6;k++)r-=w[j*N+nb[6*x+k]];Kw[j*N+x]=t*r;}
  V u(n*N),nn(N); double pm=0; for(double p:P)pm=max(pm,p);
  for(int a=0;a<N;a++){ if(P[a]<1e-9*o)continue; const double*B=&I[a*n*n]; // u_j(x)=sum_i phi_i(x-a) B_{ji}; G(x,y)=sum_j w_j(x) u_j(y)
    for(int j=0;j<n;j++)for(int x=0;x<N;x++){double r=0;int xa=diff[x*N+a];for(int i=0;i<n;i++)r+=T.o[i*N+xa]*B[j*n+i];u[j*N+x]=r;}
    double ek=0,ev=0; for(int x=0;x<N;x++){double r=0;for(int j=0;j<n;j++){r+=w[j*N+x]*u[j*N+x];ek+=Kw[j*N+x]*u[j*N+x];}nn[x]=r;}
    for(int x=0;x<N;x++){ double q=nn[x]; ev+=4*D*q*q*q+Q*q*q*q*q; for(int dd:disp){ int y=diff[x*N+dd]; double g1=0,g2=0; for(int j=0;j<n;j++){g1+=w[j*N+x]*u[j*N+y];g2+=w[j*N+y]*u[j*N+x];} ev+=0.5*U[dd]*(16*q*nn[y]-4*g1*g2); } }
    if(c2!=0){ static thread_local V AA; AA.resize(n*n*N); for(int x=0;x<N;x++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)AA[x*n*n+i*n+j]=w[i*N+x]*u[j*N+x];
      for(int x=0;x<N;x++){double B2[16];for(int m=0;m<n*n;m++){double r=0;for(int k=0;k<6;k++)r+=AA[nb[6*x+k]*n*n+m];B2[m]=AA[x*n*n+m]+st3*r;}ev+=dens(B2);} }
    e+=P[a]/o*(4*ek+ev); v+=P[a]/o*ev; } }
int main(int c,char**av){ for(int i=1;i<c;i++){string s=av[i];auto p=s.find('=');kv[s.substr(0,p)]=s.substr(p+1);}
  L=g("L",8);N=L*L*L;n=g("n",3);t=g("t",10.5794);Cf=g("Cf",0);s1=g("s",0);C0=g("C0",0);C1=g("C1",0);D=g("D",0);Q=g("Q",0);st3=g("st",0);c2=g("c2",0);c3=g("c3",0);c4=g("c4",0);dt=g("dt",0.002); int M=g("walkers",400); double beta=g("beta",1),eqb=g("eqbeta",0.3); int meas=g("meas",25);
  F1.resize(L*L);B1.resize(L*L);for(int i=0;i<L;i++)for(int j=0;j<L;j++){double p=2*M_PI*((i*j)%L)/L;F1[i*L+j]=cd(cos(p),-sin(p));B1[i*L+j]=cd(cos(p),sin(p));}
  auto id=[&](int x,int y,int z){return (((x+L)%L)*L+(y+L)%L)*L+(z+L)%L;}; nb.resize(6*N);diff.resize(N*N);
  for(int x=0;x<N;x++){int X=x/(L*L),Y=(x/L)%L,Z=x%L; int q[6]={id(X+1,Y,Z),id(X-1,Y,Z),id(X,Y+1,Z),id(X,Y-1,Z),id(X,Y,Z+1),id(X,Y,Z-1)};for(int k=0;k<6;k++)nb[6*x+k]=q[k]; for(int y=0;y<N;y++)diff[x*N+y]=id(X-y/(L*L),Y-(y/L)%L,Z-y%L);}
  U.assign(N,0); {V f(N,0.);f[0]=1;for(int k=0;k<6;k++)f[nb[k]]+=s1; for(int a=0;a<N;a++)for(int m=0;m<N;m++)U[a]+=Cf*f[m]*f[diff[m*N+a]]; U[0]+=C0; for(int k=0;k<6;k++)U[nb[k]]+=C1;} for(int a=0;a<N;a++)if(fabs(U[a])>1e-12)disp.push_back(a);
  bool sm=c2!=0; if(sm&&(C0!=0||D!=0||Q!=0)){puts("use one field");return 1;} double Cs=C0-6*C1,Ds=D,Qs=Q; double ph=sm?c3/c2:0,lam=sm?-c2/(ph*ph):0; if(sm&&(ph>=0||lam<=0)){puts("sign");return 1;} double m3[3]={1,1,1},w3[3]={1,0,0}; bool site=(Cs!=0||Ds!=0||Qs!=0);
  if(site){ // three-point Gauss rule with moments E[m^k]=exp(-dt V(k)), k=0..4, V(0)=V(1)=0
    double mu[5]={1,1,exp(-dt*Cs),exp(-dt*(3*Cs+Ds)),exp(-dt*(6*Cs+4*Ds+Qs))}; double v2=mu[2]-1; double c3=mu[3]-3*mu[2]+2,c4=mu[4]-4*mu[3]+6*mu[2]-3; if(v2<0||c4*v2-c3*c3-v2*v2*v2<-1e-15){printf("{\"error\":\"action is not sign free\"}\n");return 1;}
    // central moments: Jacobi matrix a0=0,b1^2=v2,a1=c3/v2,b2^2=(c4-c3^2/v2-v2^2)/v2 ; node at three eigenvalues of general cubic
    double a1=c3/v2,b1=v2,b2=max(0.,(c4-c3*c3/v2-v2*v2)/v2); // choose third diagonal a2=0: matches moments 0..4
    auto cub=[&](double x){return -( -x*((a1-x)*(0-x)-b2) - b1*(0-x) );}; // -det(J-x)
    double R=5*sqrt(b1+b2)+fabs(a1)+1; V rt; int G=200000; double px=-R,pf=cub(-R); for(int i=1;i<=G;i++){double x=-R+2*R*i/G,f=cub(x); if(pf==0||pf*f<0){double lo=px,hi=x,fl=pf;for(int it=0;it<100;it++){double m=(lo+hi)/2,fm=cub(m);if(fl*fm<=0)hi=m;else{lo=m;fl=fm;}}rt.push_back((lo+hi)/2);} px=x;pf=f;}
    if(rt.size()!=3){printf("{\"error\":\"quadrature %d roots\"}\n",(int)rt.size());return 1;}
    for(int k=0;k<3;k++){double x=rt[k],p1=x/sqrt(b1),p2=((x-a1)*p1-sqrt(b1))/sqrt(b2);w3[k]=1/(1+p1*p1+p2*p2);m3[k]=1+x;} 
    double chk=0;for(int k=0;k<=4;k++){double r=0;for(int q=0;q<3;q++)r+=w3[q]*pow(m3[q],k);chk=max(chk,fabs(r-mu[k]));} fprintf(stderr,"site field m %.4f %.4f %.4f w %.4f %.4f %.4f moment error %.1e\n",m3[0],m3[1],m3[2],w3[0],w3[1],w3[2],chk); if(chk>1e-10)return 1; }
  double one=exp(-dt*3*fabs(C1)); if(sm)one*=exp(-dt*lam*ph*(1+6*st3)); // one-body remnant of the bond rewriting, per particle
  { V f(N,0.);f[0]=1;for(int k=0;k<6;k++)f[nb[k]]+=s1; double f2=0;for(double z:f)f2+=z*z; double r=-Cf*f2/2; one*=exp(-dt*r); }   // normal ordering of the smeared term
  V orb(n*N); {FILE*f=fopen(kv["orb"].c_str(),"rb"); if(!f||fread(orb.data(),8,n*N,f)!=(size_t)(n*N)){puts("orb");return 1;}fclose(f);}
  V Kf=kmat(dt),Kh=kmat(dt/2),Km=kmat(-dt/2); Trial T,Tp; T.set(orb); {V o2=orb;for(int j=0;j<n;j++)kin(&o2[j*N],Kh);Tp.set(o2);}
  vector<V> W(M,orb); V wt(M,1.),O(M); vector<mt19937_64> rng; for(int i=0;i<omp_get_max_threads();i++)rng.emplace_back((long)g("seed",1)*1000+i);
  for(auto&w:W)for(int j=0;j<n;j++)kin(&w[j*N],Kh);    // chi = exp(-dt K/2) Phi
  vector<V> nd(M,V(N)); {V Oa;double o=ovl(Tp,W[0].data(),Oa,0,0,nd[0].data());for(int i=0;i<M;i++){O[i]=o;nd[i]=nd[0];}}
  double sf=Cf<0?sqrt(-Cf*dt):0,sb=C1<0?sqrt(-C1*dt):0; int steps=lround(beta/dt),eq=lround(eqb/dt); double lgrow=0; V trE,trB; 
  double ET=0; double el0,ov0,vv,ww; {V w=orb; eloc(T,w.data(),ov0,el0,vv,ww);} ET=el0; printf("{\"E_trial\":%.6f,\"V_trial\":%.6f,\"P0_weight\":%.6f",el0,vv,ov0/N); fflush(stdout);
  FILE*tr=kv.count("out")?fopen(kv["out"].c_str(),"w"):0; if(tr)fprintf(tr,"# beta E_mix lnZ E_growth W_eff V_mix\n");
  double lnZ=0,lastln=0; V Es,Gs,Vs; double sw0=M;
  for(int st=1;st<=steps;st++){
    #pragma omp parallel for schedule(dynamic,4)
    for(int i=0;i<M;i++){ if(wt[i]<=0)continue; auto&r=rng[omp_get_thread_num()]; normal_distribution<double> nr; uniform_real_distribution<double> ur; V&w=W[i];V&q=nd[i]; static thread_local V h,mul,Oa; h.assign(N,0.);mul.assign(N,1.); double lw=0;
      if(sf>0)for(int x=0;x<N;x++){double b=q[x];for(int k=0;k<6;k++)b+=s1*q[nb[6*x+k]];b*=4*sf;double y=nr(r);double f=y+b;lw+=-y*b-0.5*b*b;h[x]+=sf*f;for(int k=0;k<6;k++)h[nb[6*x+k]]+=sf*s1*f;}
      if(sb>0)for(int x=0;x<N;x++)for(int k=0;k<6;k+=2){int y2=nb[6*x+k];double b=4*sb*(q[x]+q[y2]);double y=nr(r);double f=y+b;lw+=-y*b-0.5*b*b;h[x]+=sb*f;h[y2]+=sb*f;}
      if(site)for(int x=0;x<N;x++){double p[3],sp=0,qq=q[x];for(int k=0;k<3;k++){double z=1+(m3[k]-1)*min(1.,max(0.,qq));z*=z;p[k]=w3[k]*(z*z+1e-3);sp+=p[k];}double u=ur(r)*sp;int k=u<p[0]?0:(u<p[0]+p[1]?1:2);lw+=log(w3[k]*sp/p[k]);mul[x]=m3[k];}
      if(sm)for(int x=0;x<N;x++){double qq=q[x];for(int k=0;k<6;k++)qq+=st3*q[nb[6*x+k]]; double z=1+ph*min(0.9/fabs(ph),max(0.,qq));z*=z;z=z*z+0.02; int k=poisson_distribution<int>(lam*dt*z)(r); lw+=lam*dt*(z-1)-k*log(z);
        for(int c=0;c<k;c++){mul[x]*=1+ph;for(int d=0;d<6;d+=L==2?2:1)mul[nb[6*x+d]]*=1+(L==2?2:1)*st3*ph;}}
      for(int x=0;x<N;x++){double m=mul[x]*exp(h[x])*one;for(int j=0;j<n;j++)w[j*N+x]*=m;}
      for(int j=0;j<n;j++)kin(&w[j*N],Kf);
      double o=ovl(Tp,w.data(),Oa,0,0,q.data()); wt[i]*=exp(lw+dt*ET)*o/O[i]; O[i]=o;
      if(st%10==0){ double sc=1; for(int j=0;j<n;j++){for(int k=0;k<j;k++){double d=0;for(int x=0;x<N;x++)d+=w[j*N+x]*w[k*N+x];for(int x=0;x<N;x++)w[j*N+x]-=d*w[k*N+x];}double d=0;for(int x=0;x<N;x++)d+=w[j*N+x]*w[j*N+x];d=1/sqrt(d);sc*=d;for(int x=0;x<N;x++)w[j*N+x]*=d;} O[i]*=sc*sc*sc*sc; } }
    double sw=0,s2=0;for(double z:wt){sw+=z;s2+=z*z;}
    if(st%meas==0||st==1){ double a=0,b=0,vs=0;
      #pragma omp parallel for reduction(+:a,b,vs) schedule(dynamic,4)
      for(int i=0;i<M;i++){ if(wt[i]<=0)continue; V w=W[i];for(int j=0;j<n;j++)kin(&w[j*N],Km);double o,e,v,x2;eloc(T,w.data(),o,e,v,x2);double z=wt[i]*o/O[i];a+=z*e;b+=z;vs+=z*v;}
      double l=lnZ+log(sw/sw0)-dt*ET*0; double lz=l; double Eg=ET-(lz-lastln)/(dt*(st==1?1:(st==meas?meas-1:meas))); lastln=lz; double be=st*dt; if(tr){fprintf(tr,"%.5f %.6f %.6f %.6f %.1f %.4f\n",be,a/b,lz-ET*be,Eg,sw*sw/s2,vs/b);fflush(tr);} if(st>eq){Es.push_back(a/b);Gs.push_back(Eg);Vs.push_back(vs/b);} }
    if(st%5==0){ // comb
      lnZ+=log(sw/sw0); uniform_real_distribution<double> ur; double u=ur(rng[0]),acc=0; vector<int> cnt(M,0); int k=0; for(int i=0;i<M;i++){acc+=wt[i]/sw*M;while(k<M&&k+u<acc){cnt[i]++;k++;}} vector<int> fr;for(int i=0;i<M;i++)if(!cnt[i])fr.push_back(i); int f=0; for(int i=0;i<M;i++)while(cnt[i]>1&&f<(int)fr.size()){int j=fr[f++];W[j]=W[i];nd[j]=nd[i];O[j]=O[i];cnt[i]--;} fill(wt.begin(),wt.end(),1.); } }
  if(kv.count("dump")){FILE*f=fopen(kv["dump"].c_str(),"wb");for(auto&w:W)fwrite(w.data(),8,n*N,f);fclose(f);}
  auto blk=[&](V&x,double&m,double&e){ m=0;for(double z:x)m+=z;m/=x.size();e=0;int nbk=min<int>(20,x.size()/2);if(nbk<2)return;int l=x.size()/nbk;double s=0;for(int b=0;b<nbk;b++){double r=0;for(int i=0;i<l;i++)r+=x[b*l+i];r=r/l-m;s+=r*r;}e=sqrt(s/nbk/(nbk-1)); };
  double m,e,gm,ge,vm,ve; blk(Es,m,e);blk(Gs,gm,ge);blk(Vs,vm,ve);
  printf(",\"L\":%d,\"A\":%d,\"t\":%.6f,\"Cf\":%.6f,\"s\":%.4f,\"C0\":%.6f,\"C1\":%.6f,\"D\":%.6f,\"Q\":%.6f,\"st\":%.4f,\"c2\":%.6f,\"c3\":%.6f,\"c4\":%.6f,\"dt\":%g,\"walkers\":%d,\"beta\":%g,\"eqbeta\":%g,\"E_mix\":%.5f,\"err\":%.5f,\"E_growth\":%.5f,\"err_growth\":%.5f,\"V_mix\":%.4f}\n",L,4*n,t,Cf,s1,C0,C1,D,Q,st3,c2,c3,c4,dt,M,beta,eqb,m,e,gm,ge,vm); }
