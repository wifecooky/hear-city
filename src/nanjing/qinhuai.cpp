// The bank and the moving boat each have a separate water line.
// Samples are linear-interpolated from the actual illuminated RGBA layers.
#include <cmath>
#include <algorithm>
#include <cstdint>
using U=unsigned char;
static inline float sat(float x){return std::min(1.f,std::max(0.f,x));}
static inline float sq(float x){return x*x;}
static inline float pow4(float x){return sq(sq(x));}
static inline float gauss(float x){return 1.f/sq(1.f+sq(x));}
static inline float wave(float x) {
    // A wrapped polynomial keeps phase coherent far from the camera.
    constexpr float inv=.1591549430918953f;
    float z=x*inv+.5f;
    z=(z-floorf(z))-.5f;
    z=16.f*z*(.5f-fabsf(z));
    return z*(.775f+.225f*fabsf(z));
}
static inline void sample(const U* a,int w,int h,float x,float y,float* c){
    x=std::min(w-1.002f,std::max(0.f,x));
    y=std::min(h-1.002f,std::max(0.f,y));
    int i=int(x),j=int(y);
    const U *p=a+4*(w*j+i);
    const U *q=p+4*w;
    float u=x-i,v=y-j;
    for(int k=0;k<4;k++){
        float m=p[k]+u*(p[k+4]-p[k]);
        float n=q[k]+u*(q[k+4]-q[k]);
        c[k]=m+v*(n-m);
    }
}
extern "C" void river(const U* bank,int w,int h,const U* ship,int a,int b,U* out,int nx,int ny,float t,float bx,float by,float mag,int night){
    float rate=w/1600.f, sr=a/668.f;
    const float sea[3]={night?13.f:57.f,night?30.f:41.f,night?59.f:64.f};
    for(int j=0;j<ny;j++){
        float v=(j+.5f)/ny;
        float y=372*v, z=log1pf(v*3.4f)*135;
        float breeze=0.68f*wave(1.72f*t+.27f*z)+.5f*wave(.81f*t-.16f*z);
        for(int i=0;i<nx;i++){
            float x=(i+.5f)*(1600.f/nx);
            float l=(x-800.f)/(1+.7f*v);
            float m=wave(.021f*l-.12f*z+.81f*t);
            float k=wave(.029f*l+.27f*z+1.57f*t+m);
            float slow=wave(.012f*l+.227f*z-1.27f*t+.75f*k);
            float fine=wave(.034f*l+1.13f*z-2.9f*t+.91f*m+1.31f*k);
            float fine2=wave(-.046f*l+1.78f*z+3.6f*t+1.8f*slow+breeze);
            float chop=.45f*wave(.009f*l+.63f*z+1.8f*t+k)+.43f*fine+.34f*fine2+.32f*k;
            float dx=(1.55f+12*v)*(.59f*slow+.51f*chop+.25f*m);
            float dh=sat(y/28)*(5.4f+24*v)*(chop+.24f*slow);
            float y0=528-y*.97f+dh;
            float x0=x+dx;
            if(x0<0)x0=-x0;
            if(x0>1599)x0=3198-x0;
            float c[4]={};
            sample(bank,w,h,x0*rate,y0*(h/532.f),c);
            float caustic=.88f+.085f*k+.14f*fine+.045f*m;
            float refl=(.90f-.49f*v)*caustic;
            float yboat=528+y-by,xboat=(x-bx)/mag;
            float glow=0;
            for(int r=0;r<3;r++)c[r]=sea[r]+refl*(c[r]-sea[r]);
            if(yboat>0 && yboat<255*mag && fabsf(xboat)<354){
                float sh[4];
                float dist=yboat/mag;
                float inv=262.f-dist+(dh*.8f+4.1f*chop)*sat(dist/42.f);
                sample(ship,a,b,(334+xboat+dx*1.37f)*sr,inv*(b/275.f),sh);
                float alpha=(.83f-.38f*dist/255.f)*sat((255-dist)/34.f)*caustic;
                for(int k=0;k<3;k++) c[k]=c[k]*(1-alpha*sh[3]/255)+sh[k]*alpha;
                glow=gauss((xboat+9)/171)*.49f;
            }
            float lune=gauss((x-(night?1278:858)+13*slow)/(22.f+95.f*v));
            float lanterns=(gauss((x-800+24*k)/(29+62*v))+gauss((x-1540)/(24+64*v))+gauss((x-96)/(29+54*v)));
            float spec=pow4(sat(.58f*fine+.39f*fine2+.42f*slow+.21f));
            float gx=(133*lune+68*lanterns+107*glow+12)*spec;
            float d= (xboat+244);
            if(d<0){
                float bow=(yboat/mag-7+.102f*d+1.9f*k);
                float stern=(yboat/mag-9-.135f*d+3.8f*slow);
                float tail=sat(1+d/540);
                gx+=tail*(51*gauss(bow/3)+87*gauss(stern/5))*(.57f+.41f*fine);
            }
            if(fabsf(xboat)<290 && fabsf(yboat)<19){
                float ao=gauss((yboat-2)*.16f)*sat((271-fabsf(xboat))*.02f);
                for(int r=0;r<3;r++)c[r]*=1-.67f*ao;
            }
            U* o=out+4*(j*nx+i);
            const float gain[3]={1,.75f,.41f};
            for(int r=0;r<3;r++)o[r]=U(std::clamp(c[r]+gain[r]*gx,0.f,255.f));
            o[3]=255;
        }
    }
}
