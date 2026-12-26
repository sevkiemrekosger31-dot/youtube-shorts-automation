#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// D2Q9; maske dosyasi: NX*NY uint8. cikti: girdap (uint8) ve kaldirma kuvveti
int main(int c,char**v){int NX=atoi(v[1]),NY=atoi(v[2]);float u0=atof(v[3]),nu=atof(v[4]);int warm=atoi(v[5]),every=atoi(v[6]),nf=atoi(v[7]);
 int N=NX*NY;unsigned char*m=malloc(N);FILE*f=fopen(v[8],"rb");fread(m,1,N,f);fclose(f);
 static const int ex[9]={0,1,0,-1,0,1,-1,-1,1},ey[9]={0,0,1,0,-1,1,1,-1,-1},op[9]={0,3,4,1,2,7,8,5,6};static const float w[9]={4/9.f,1/9.f,1/9.f,1/9.f,1/9.f,1/36.f,1/36.f,1/36.f,1/36.f};
 float*A[9],*B[9];for(int k=0;k<9;k++){A[k]=malloc(N*4);B[k]=malloc(N*4);}
 float*ux=calloc(N,4),*uy=calloc(N,4);
 for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){int i=y*NX+x;float vx=u0,vy=(x<NX/2)?u0*.06f*sinf(6.28f*x/60.f):0;float q=vx*vx+vy*vy;for(int k=0;k<9;k++){float e=ex[k]*vx+ey[k]*vy;A[k][i]=w[k]*(1+3*e+4.5f*e*e-1.5f*q);}}
 float om=1/(3*nu+.5f);FILE*o=fopen(v[9],"wb"),*lf=fopen(v[10],"w");unsigned char*out=malloc(N);
 int T=warm+every*nf;for(int t=0;t<=T;t++){float lift=0;
  for(int y=0;y<NY;y++){int yu=(y+1)%NY,yd=(y+NY-1)%NY;for(int x=1;x<NX-1;x++){int i=y*NX+x;if(m[i])continue;float g[9];
    for(int k=0;k<9;k++){int yy=ey[k]==1?yd:ey[k]==-1?yu:y;int j=yy*NX+x-ex[k];if(m[j]){g[k]=A[op[k]][i];lift+=2*g[k]*-ey[k];}else g[k]=A[k][j];}
    float r=0;for(int k=0;k<9;k++)r+=g[k];float vx=(g[1]+g[5]+g[8]-g[3]-g[6]-g[7])/r,vy=(g[2]+g[5]+g[6]-g[4]-g[7]-g[8])/r;ux[i]=vx;uy[i]=vy;float q=1-1.5f*(vx*vx+vy*vy);
    float loc=om; if(x>NX-40) loc=1/(3*(nu+.004f*(x-NX+40))+.5f);
    for(int k=0;k<9;k++){float e=ex[k]*vx+ey[k]*vy;B[k][i]=g[k]+loc*(w[k]*r*(q+3*e+4.5f*e*e)-g[k]);}}
   int i=y*NX;float q=u0*u0;for(int k=0;k<9;k++){float e=ex[k]*u0;B[k][i]=w[k]*(1+3*e+4.5f*e*e-1.5f*q);B[k][i+NX-1]=B[k][i+NX-2];}ux[i]=u0;}
  for(int k=0;k<9;k++){float*z=A[k];A[k]=B[k];B[k]=z;}
  if(t>=warm&&(t-warm)%every==0&&(t-warm)/every<nf){for(int y=1;y<NY-1;y++)for(int x=1;x<NX-1;x++){int i=y*NX+x;float c=(uy[i+1]-uy[i-1])-(ux[i+NX]-ux[i-NX]);if(m[i])c=0;float s=127.5f+c/u0*900.f;out[i]=s<0?0:s>255?255:s;}fwrite(out,1,N,o);fprintf(lf,"%f\n",lift);}
 }fclose(o);fclose(lf);return 0;}
