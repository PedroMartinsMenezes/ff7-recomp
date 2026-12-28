#include <math.h>
/* v: ntri*3*(x,y,z,r,g,b,a,u,v), tex index por tri; saida RGB float + z */
void ras(int nt,const float*v,const int*ti,const unsigned char**tx,const int*tw,const int*th,int W,int H,float*rgb,float*zb){
 for(int t=0;t<nt;t++){const float*a=v+t*27,*b=a+9,*c=b+9;
  float A=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);if(fabsf(A)<1e-9)continue;
  float x0=fminf(a[0],fminf(b[0],c[0])),x1=fmaxf(a[0],fmaxf(b[0],c[0])),y0=fminf(a[1],fminf(b[1],c[1])),y1=fmaxf(a[1],fmaxf(b[1],c[1]));
  int X0=x0<0?0:x0,X1=x1>W-1?W-1:x1,Y0=y0<0?0:y0,Y1=y1>H-1?H-1:y1;
  for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){float px=x+.5f,py=y+.5f;
   float w0=((b[0]-px)*(c[1]-py)-(b[1]-py)*(c[0]-px))/A,w1=((c[0]-px)*(a[1]-py)-(c[1]-py)*(a[0]-px))/A,w2=1-w0-w1;
   if(w0<0||w1<0||w2<0)continue;float z=w0*a[2]+w1*b[2]+w2*c[2];float*Z=zb+y*W+x;if(z<=*Z)continue;
   float q[6];for(int k=0;k<6;k++)q[k]=w0*a[3+k]+w1*b[3+k]+w2*c[3+k];
   float al=q[3];int T=ti[t];if(T>=0){int u=q[4]*tw[T],vv=q[5]*th[T];if(u<0)u=0;if(vv<0)vv=0;if(u>=tw[T])u=tw[T]-1;if(vv>=th[T])vv=th[T]-1;const unsigned char*p=tx[T]+4*(vv*tw[T]+u);if(!p[3])continue;al*=p[3]/255.f;for(int k=0;k<3;k++)q[k]*=p[k];}
   else for(int k=0;k<3;k++)q[k]*=255;
   float*o=rgb+3*(y*W+x);if(al<.99f){for(int k=0;k<3;k++)o[k]=o[k]*(1-al)+q[k]*al;}else{for(int k=0;k<3;k++)o[k]=q[k];*Z=z;}
  }}}
