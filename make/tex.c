/* building fronts, streets, roof and rubble surfaces: colour, height->normal, (occlusion, roughness, glass) ; all tile */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#define F float
static F cl(F x,F a,F b){return x<a?a:x>b?b:x;}static F ss(F a,F b,F x){F t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);}static F mx(F a,F b,F t){return a+(b-a)*t;}
static uint32_t H(int x,int y,int s){uint32_t h=x*374761393u+y*668265263u+s*1274126177u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}static F hf(int x,int y,int s){return(H(x,y,s)&0xffff)/65535.f;}
static F vn(F x,F y,int px,int py,int s){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);
#define M(q,p) (((q)%(p)+(p))%(p))
 return mx(mx(hf(M(i,px),M(j,py),s),hf(M(i+1,px),M(j,py),s),a),mx(hf(M(i,px),M(j+1,py),s),hf(M(i+1,px),M(j+1,py),s),a),b);}
static F fb(F u,F v,int fx,int fy,int o,int s){F a=.5,t=0,r=0;for(int i=0;i<o;i++){r+=a*vn(u*fx,v*fy,fx,fy,s+i);t+=a;a*=.5f;fx*=2;fy*=2;}return r/t;}
static F cell(F u,F v,int f,int s,F*id){F x=u*f,y=v*f;int i=floorf(x),j=floorf(y);F a=9,b=9;for(int q=-1;q<2;q++)for(int p=-1;p<2;p++){int X=M(i+p,f),Y=M(j+q,f);F dx=i+p+hf(X,Y,s)-x,dy=j+q+hf(X,Y,s+1)-y,d=dx*dx+dy*dy;if(d<a){b=a;a=d;*id=hf(X,Y,s+2);}else if(d<b)b=d;}return sqrtf(b)-sqrtf(a);}
typedef struct{F r,g,b,h,ro,gl,ao;}T;
static F box(F x,F a,F b,F e){return ss(a-e,a+e,x)*(1-ss(b-e,b+e,x));}
static T mk(F r,F g,F b,F h,F ro){T t={r,g,b,h,ro,0,1};return t;}
static void set(T*t,F r,F g,F b,F k){t->r=mx(t->r,r,k);t->g=mx(t->g,g,k);t->b=mx(t->b,b,k);}
static T fac(int st,F u,F v){/* v up. 8x8 bays */F x=u*8,y=v*8;int i=x,j=y;F a=x-i,b=y-j;F n=fb(u,v,8,8,6,3),n2=fb(u,v,64,64,3,9),st1=fb(u,v*.999f,96,2,4,21);T t;F wx0=.2f,wx1=.8f,wy0=.26f,wy1=.84f,fr=.03f,dp=.5f;F e=.008f;
 if(st==0){F k=.42f+.22f*(n-.5f);t=mk(k*1.02f,k*.97f,k*.88f,.8f+.03f*n2,.88f);F pn=fminf(fminf(a,1-a)*1.f,fminf(b,1-b));t.h-=.05f*(1-ss(.0f,.012f,pn));wx0=.14f;wx1=.86f;}
 if(st==1){int row=floorf(v*128);F bx=u*48+(row&1)*.5f,by=v*128-row;int bi=floorf(bx);F ba=bx-bi;F m=box(ba,.03f,.97f,.02f)*box(by,.1f,.9f,.07f);F q=hf(M(bi,48),row,7);t=mk(mx(.30f,.44f,q),mx(.13f,.19f,q),mx(.09f,.12f,q),.8f+.05f*m+.015f*q,.9f);set(&t,.42f,.39f,.35f,(1-m)*.85f);F k=.75f+.5f*n;t.r*=k;t.g*=k;t.b*=k;wx0=.27f;wx1=.73f;wy0=.2f;wy1=.86f;/* stone lintel and sill */F l=box(a,.21f,.79f,e)*(box(b,.13f,.2f,e)+box(b,.86f,.95f,e));if(l>0){set(&t,.5f,.47f,.41f,l);t.h=mx(t.h,.94f,l);}}
 if(st==2){t=mk(.09f,.10f,.11f,.8f,.35f);wx0=.025f;wx1=.975f;wy0=.2f;wy1=.985f;fr=.006f;dp=.08f;F sp=box(b,.0f,.2f,e);set(&t,.055f,.08f,.095f,sp);t.ro=mx(t.ro,.16f,sp);t.h-=.05f*sp;}
 if(st==3){F k=.50f+.2f*(n-.5f);t=mk(k*1.06f,k*.96f,k*.80f,.62f,.82f);F p=1-box(a,.17f,.83f,.01f);t.h+=p*.32f;F fl=box(a,.04f,.13f,.006f)+box(a,.87f,.96f,.006f);t.h-=fl*.1f;wx0=.2f;wx1=.8f;wy0=.24f;wy1=.96f;if(p<.5f&&b<.24f){F c=fabsf(a-.5f)*4,z=fabsf(c-b*5);t.h+=.1f*(1-ss(.1f,.2f,fabsf(z-floorf(z+.5f))));set(&t,.30f,.27f,.21f,.6f);}F jn=fminf(fabsf(b*3-floorf(b*3+.5f)),1);t.h-=.04f*(1-ss(0,.03f,jn))*p;}
 if(st==4){F k=.62f+.16f*(n-.5f);t=mk(k*.95f,k*.97f,k*1.f,.85f,.6f);wx0=-.01f;wx1=1.01f;wy0=.36f;wy1=.88f;F pn=fminf(a,1-a);t.h-=.05f*(1-ss(.0f,.01f,pn))*(b<.36f||b>.88f);F l=box(b,.9f,.985f,.006f);t.h+=.1f*l;}
 if(st==5){/* corrugated warehouse / container wall */F r=.5f+.5f*sinf(u*6.28318f*64);F k=.34f+.12f*(n-.5f);t=mk(k*.8f,k*.95f,k,.6f+.25f*r,.55f);F ru=ss(.52f,.72f,fb(u,v,10,5,6,33)+.12f*st1);set(&t,.26f,.11f,.045f,ru);t.ro=mx(t.ro,.92f,ru);wy0=.62f;wy1=.86f;wx0=.1f;wx1=.9f;if(j%4!=2){wx0=2;wx1=3;}}
 F w=box(a,wx0,wx1,.004f)*box(b,wy0,wy1,.004f);if(w>.01f){/* frame, then glass set back */F in=box(a,wx0+fr,wx1-fr,.004f)*box(b,wy0+fr,wy1-fr,.004f);F mul=0;F c=(a-wx0)/(wx1-wx0),d=(b-wy0)/(wy1-wy0);if(st==0)mul=box(c,.49f,.51f,.004f);if(st==1)mul=fmaxf(box(d,.48f,.52f,.006f),box(c,.485f,.515f,.004f));if(st==2)mul=box(c,.493f,.507f,.003f);if(st==3)mul=fmaxf(box(c,.32f,.35f,.004f),fmaxf(box(c,.65f,.68f,.004f),box(d,.68f,.71f,.006f)));if(st==4)mul=box(c*2-floorf(c*2),.0f,.02f,.004f)+box(c*2-floorf(c*2),.98f,1.f,.004f);if(st==5)mul=box(c*4-floorf(c*4),.0f,.05f,.01f);
  F g=in*(1-cl(mul,0,1));T f=t;F fc=st==2?.05f:st==1?.5f:.17f;set(&f,fc,fc,fc*.97f,1);f.h=t.h-dp*.55f;f.ro=.5f;T gl=f;F wob=hf(i,j,55);set(&gl,.022f,.028f,.032f,1);gl.h=t.h-dp+.012f*fb(u,v,16,16,2,61);gl.ro=.05f+.07f*wob+.12f*ss(.55f,.8f,fb(u,v,24,24,4,71));gl.gl=1;T o=g>.5f?gl:f;t.r=mx(t.r,o.r,w);t.g=mx(t.g,o.g,w);t.b=mx(t.b,o.b,w);t.h=mx(t.h,o.h,w);t.ro=mx(t.ro,o.ro,w);t.gl=g*w;
  /* soft shade inside the reveal */F ed=fminf(fminf(a-wx0,wx1-a),fminf(b-wy0,(wy1-b)*.45f));if(st!=2)t.ao*=mx(.35f,1,ss(0,.1f,ed));}
 else{/* dirt: under sills and down from joints */F under=st==2?0:box(a,wx0,wx1,.05f)*ss(wy0-.24f,wy0,b)*(b<wy0);F gr=cl((st1-.42f)*1.5f,0,.6f)*(.4f+.8f*under)+ss(.55f,.85f,n)*.3f;t.r*=1-gr*.72f;t.g*=1-gr*.7f;t.b*=1-gr*.66f;t.ro=cl(t.ro+gr*.1f,0,1);F ed=fminf(fabsf(b-wy1),fabsf(b-wy0));t.ao*=mx(.75f,1,ss(0,.09f,ed));}
 t.r*=.9f+.2f*n2;t.g*=.9f+.2f*n2;t.b*=.9f+.2f*n2;return t;}
/* one city block: roads round the edge, footpath, paved middle. 24 units across */
static T blk(F u,F v){F S=24,x=u*S,y=v*S;F ex=fminf(x,S-x),ey=fminf(y,S-y),m=fminf(ex,ey);F n=fb(u,v,12,12,7,5),f=fb(u,v,256,256,3,8),n3=fb(u,v,5,5,5,77);F RW=3.9f;T t;
 if(m<RW){F k=.082f+.05f*(n-.5f)+.05f*(f-.5f);t=mk(k,k*1.01f,k*1.04f,.4f+.06f*f,.86f);/* patches and cracks */F id;F c=cell(u+.01f*n,v+.01f*fb(u,v,9,9,5,2),16,40,&id);F cr=1-ss(.0f,.03f,c);cr*=ss(.5f,.7f,n3+.2f*id);t.h-=.16f*cr;t.r*=1-.5f*cr;t.g*=1-.5f*cr;t.b*=1-.5f*cr;if(id>.86f){F p=ss(.02f,.05f,c);set(&t,.042f,.043f,.046f,p);t.h+=.03f*p;}
  int hz=ey<ex;F al=hz?x:y,ac=hz?ey:ex;int cross=ex<RW&&ey<RW;F wear=ss(.28f,.55f,fb(u,v,60,60,4,66));F L=0;F Y=0;if(!cross){/* double yellow centre, dashed lanes */Y=box(ac,.07f,.15f,.012f);F da=al/1.6f;da-=floorf(da);L=box(ac,1.72f,1.82f,.012f)*box(da,.1f,.6f,.01f);F en=fminf(al-RW,S-RW-al);/* crossing + stop bar */if(en<1.35f){Y=0;L=0;F z=ac*1.55f;z-=floorf(z);L=box(en,.3f,1.15f,.01f)*box(z,.22f,.78f,.015f);}else if(en<1.65f){Y=0;L=box(en,1.47f,1.6f,.012f)*(ac>.1f);}}
  set(&t,.62f,.62f,.59f,L*wear*.85f);set(&t,.60f,.38f,.045f,Y*wear*.85f);t.ro-=.15f*(L+Y)*wear;/* oil line, tyre polish */F tr=box(fabsf(ac-1.f),.25f,.5f,.12f)+box(fabsf(ac-2.8f),.25f,.5f,.12f);t.r*=1-.22f*tr;t.g*=1-.22f*tr;t.b*=1-.2f*tr;t.ro-=.08f*tr;
  /* manholes */F mxx=fmodf(al,8)-4.2f,my=ac-2.75f,q=sqrtf(mxx*mxx+my*my);if(!cross&&q<.27f){F ri=sinf(mxx*60)*sinf(my*60);set(&t,.06f,.055f,.05f,1);t.h=.38f+.05f*ri*(q<.23f)-(q>.23f)*.1f;t.ro=.45f;}
  F pud=ss(.56f,.63f,n3+.10f*(n-.5f)+.03f*ss(.6f,0,RW-m));t.ro=mx(t.ro,.05f,pud);t.h=mx(t.h,.36f,pud*.95f);t.r*=1-.55f*pud;t.g*=1-.55f*pud;t.b*=1-.5f*pud;t.ao*=mx(.7f,1,ss(0,.3f,RW-m));}
 else{F k=.27f+.10f*(n-.5f);t=mk(k,k*.98f,k*.93f,.85f+.03f*f,.85f);F g=m<RW+1.9f?.6f:1.2f;F gx=x/g-floorf(x/g),gy=y/g-floorf(y/g);F j=fminf(fminf(gx,1-gx),fminf(gy,1-gy))*g;F q=1-ss(.0f,.022f,j);t.h-=.12f*q;F pc=hf(floorf(x/g),floorf(y/g),90);F kk=(.84f+.3f*pc)*(1-.5f*q);t.r*=kk;t.g*=kk;t.b*=kk;F cb=box(m,RW,RW+.16f,.01f);set(&t,.33f,.325f,.31f,cb);t.h=mx(t.h,.95f,cb);F id,c=cell(u,v,22,60,&id);F cr=(1-ss(0,.02f,c))*ss(.55f,.7f,n3);t.h-=.14f*cr;t.r*=1-.5f*cr;t.g*=1-.5f*cr;t.b*=1-.5f*cr;F gm=ss(.55f,.8f,fb(u,v,40,40,4,91));t.r*=1-.35f*gm;t.g*=1-.35f*gm;t.b*=1-.35f*gm;F wet=ss(.58f,.66f,n3)*.7f;t.ro=mx(t.ro,.22f,wet);t.r*=1-.35f*wet;t.g*=1-.35f*wet;t.b*=1-.3f*wet;}
 return t;}
static T roof(F u,F v){F n=fb(u,v,6,6,6,5),f=fb(u,v,200,200,2,8);F k=.15f+.1f*(n-.5f)+.09f*(f-.5f);T t=mk(k,k*.98f,k*.95f,.5f+.12f*f,.93f);F s=v*4-floorf(v*4);F q=1-ss(0,.012f,fminf(s,1-s));t.h-=.1f*q;t.r*=1-.4f*q;t.g*=1-.4f*q;t.b*=1-.4f*q;F w=ss(.56f,.64f,n);t.ro=mx(t.ro,.1f,w);t.r*=1-.5f*w;t.g*=1-.5f*w;t.b*=1-.5f*w;return t;}
static T rub(F u,F v){F id,id2;F wu=u+.03f*fb(u,v,8,8,4,1),wv=v+.03f*fb(u,v,8,8,4,2);F c=cell(wu,wv,7,3,&id),d=cell(wu,wv,26,13,&id2);F n=fb(u,v,16,16,6,5);F k=(.20f+.17f*id)*(.7f+.6f*n);T t=mk(k,k*.96f,k*.89f,.25f+.45f*id*ss(0,.12f,c)+.18f*id2*ss(0,.15f,d)+.1f*n,.92f);F a=ss(0,.12f,c)*.6f+.4f*ss(0,.16f,d);t.r*=.3f+.7f*a;t.g*=.3f+.7f*a;t.b*=.3f+.7f*a;t.ao=.4f+.6f*a;if(id2>.9f)set(&t,.28f,.10f,.05f,.7f);return t;}
static void run(const char*nm,int n,int kind,F str){T*t=malloc(sizeof(T)*n*n);
#pragma omp parallel for
 for(int y=0;y<n;y++)for(int x=0;x<n;x++){F u=(x+.5f)/n,v=(y+.5f)/n;t[y*n+x]=kind<10?fac(kind,u,v):kind==10?blk(u,v):kind==11?roof(u,v):rub(u,v);}
 uint8_t*o=malloc(n*n*9),*c=o,*q=o+n*n*3,*m=o+n*n*6;for(int y=0;y<n;y++)for(int x=0;x<n;x++){int i=y*n+x;T*p=t+i;
#define HH(a,b) t[((y+(b)+n)%n)*n+(x+(a)+n)%n].h
  F dx=(HH(1,0)-HH(-1,0))*str,dy=(HH(0,1)-HH(0,-1))*str,l=1/sqrtf(dx*dx+dy*dy+1);F ho=0;int R[4]={2,4,8,14};for(int k=0;k<4;k++)ho+=fmaxf(0,HH(R[k],0)-p->h)+fmaxf(0,HH(-R[k],0)-p->h)+fmaxf(0,HH(0,R[k])-p->h)+fmaxf(0,HH(0,-R[k])-p->h);F ao=cl(p->ao*(1-ho*.16f),.1f,1);F K[3]={p->r,p->g,p->b};for(int k=0;k<3;k++)c[i*3+k]=cl(powf(fmaxf(K[k],0),1/2.2f)*255,0,255);q[i*3]=cl((-dx*l*.5f+.5f)*255+.5f,0,255);q[i*3+1]=cl((-dy*l*.5f+.5f)*255+.5f,0,255);q[i*3+2]=(l*.5f+.5f)*255;m[i*3]=ao*255;m[i*3+1]=cl(p->ro,.03f,1)*255;m[i*3+2]=cl(p->gl,0,1)*255;}
 char f[64];sprintf(f,"tx/%s.raw",nm);FILE*fo=fopen(f,"wb");fwrite(o,9,n*n,fo);fclose(fo);}
int main(){char b[8];for(int i=0;i<6;i++){sprintf(b,"f%d",i);run(b,1024,i,5.f);}run("blk",2048,10,3.2f);run("roof",512,11,2.4f);run("rub",1024,12,5.f);}
