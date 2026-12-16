// Distort only the reflected paint, before the stonework, floating plants or hull.
#include "noise.h"
#include <vector>
#include <cstring>
using namespace std;

namespace {
using Pixel=unsigned char;
struct Water {float dx,dy,spec;};
inline float fall(float x){return 1.f/(1.f+x*x);}
inline float texture(float x,float y){return 2.f*noise(x,y)-1.f;}
Water gradient(float x,float v,float time,float boatX,float boatY,float size,
               float sa,float ca,float pitch,float tipX,float tipY,float depth,float light,bool pond) {
    float z=0.56f+depth*1.6f;
    float u=x/(1+depth*.63f);
    float y=v/(1.f+.002f*v);
    float t=time*(pond?.62f:1.f);
    float a=texture(u*.009f+t*.197f,y*.101f-t*.55f);
    float b=texture(u*.024f-t*.26f,y*.206f+a*.53f+t*.92f);
    float c=texture(u*.047f+a*.49f,y*.367f-t*1.13f);
    float q=texture(u*.117f+t*.52f,y*.87f+b*.61f-t*1.45f);
    float wind=.65f*sinf(u*.017f+y*.352f+a+.31f*b-t*1.87f);
    float grad=wind*.68f+a*.61f+b*.56f+c*.32f+q*.16f;
    float wake=0,crest=0;
    if(size>.05f) {
        float bx=(x-boatX)/size, by=(v-boatY)/size;
        // Inverse of the pinhole projection used to draw the hull.
        float depthOnRiver=by/max(.01f,pitch+by*size/1870.f);
        float lateral=bx*(1-depthOnRiver*size/1870.f);
        float along=sa*lateral+ca*depthOnRiver;
        float across=-ca*lateral+sa*depthOnRiver;
        float a0=247.f-along;
        if(a0>0 && a0<1025){
            float flare=61.f*sm(a0*.0065f)+20.f*sm(a0*.019f);
            float cross=abs(across)-flare-a0*.234f;
            float env=sm(a0*.018f)*sm((1025-a0)*.0018f)*fall(cross*.031f);
            float pulse=cosf(.124f*cross+.005f*a0+.42f*c);
            wake=.72f*pulse*env;
            crest=env*sm((pulse-.66f)*3.94f);
        }
        float rx=(x-tipX)/size,ry=(v-tipY)/(size*pitch);
        float r=sqrtf(rx*rx+ry*ry);
        if(r<265.f){
            float plume=fall(r*.0109f)*sm((265-r)*.011f);
            float pulse=sinf(.105f*r-6.4f*t+.25f*c);
            wake+=plume*(pulse*.75f+.45f*b);
            crest+=plume*sm((pulse+c*.32f-.66f)*3.35f);
        }
    }
    float near=sm(v/26.f);
    float intensity=(pond?.67f:1.f);
    float dx=(b*4.35f+a*1.8f+c*1.72f+q+3.35f*wake)*z;
    float dy=(grad*8.6f+wake*9.7f)*z;
    float streak=fall((x-light)/(.7f*v+53));
    float shine=sm((grad+q*.25f-.72f)*3.17f);
    float flash=shine*(9+streak*55)*(.38f+.62f*sm(q*.6f+.4f));
    return {near*dx*intensity,near*dy*intensity,near*(flash+grad*6.f+crest*42+q*2.2f)};
}
}
extern "C" void ripples(Pixel* data,int w,int h,float s,float ox,float oy,float level,
              float t,float bx,float by,float size,float sa,float ca,float pitch,float tipX,float tipY,float light,float night,
              float hole,float left,float cx,float cy,int pond) {
    static vector<Pixel> input;
    int start=max(0,int((oy+s*level)));
    if(start>=h)return;
    int row=max(start-2,0);
    input.resize(size_t(w)*(h-row)*4);
    memcpy(input.data(),data+size_t(w)*row*4,input.size());
    float pdf=w/1600.f;
    int dxs=max(1,int(2.55f*s));
    const float rad=hole*pdf, xmid=cx*pdf,ymid=cy*pdf;
    for(int j=start;j<h;++j) {
        float v=(j+.5f-oy)/s-level;
        if(v<0)continue;
        float depth=sm(v/405.f);
        int i0=max(0,int(left*pdf)),i1=w;
        if(hole>0){
            float k=rad*rad-(j-ymid)*(j-ymid);
            if(k<=1)continue;
            float hw=sqrtf(k);
            i0=max(i0,int(xmid-hw)+1);
            i1=min(i1,int(xmid+hw));
        }
        if(i1-i0<=2)continue;
        auto eval=[&](int i){return gradient((i+.5f-ox)/s,v,t,bx,by-level,size,sa,ca,pitch,tipX,tipY-level,depth,light,pond);};
        Water l=eval(i0);
        for(int ii=i0;ii<i1;ii+=dxs){
            Water r=eval(ii+dxs);
            int stop=min(i1,ii+dxs);
            for(int i=ii;i<stop;++i){
                float f=float(i-ii)/dxs;
                float edge=hole>0 ? sm(min(i-i0,i1-i)*.08f) : 1.f;
                float u=clamp(i+edge*s*ler(l.dx,r.dx,f),float(i0),float(i1)-1.002f);
                float vj=clamp(j+edge*s*ler(l.dy,r.dy,f),float(row),float(h)-1.002f);
                if(hole>0 && (u-xmid)*(u-xmid)+(vj-ymid)*(vj-ymid)>rad*rad-2*rad)continue;
                int x=int(u),y=int(vj);
                u-=x; vj-=y;
                const auto *a=&input[((y-row)*w+x)*4];
                auto *b=data+4*(j*w+i);
                float add=ler(l.spec,r.spec,f)*edge;
                for(int ch=0;ch<3;ch++){
                    float value=ler(ler(a[ch],a[ch+4],u),ler(a[w*4+ch],a[w*4+4+ch],u),vj);
                    b[ch]=Pixel(clamp(.5f+value+add*(ch==0?1.f:ch==1?.96f-night*.24f:.79f-night*.38f),0.f,255.f));
                }
            }
            l=r;
        }
    }
}

// Light travelling across the silk replaces the background, inside to outside.
// Both arcs share the optically projected centre even while the wrist is still rising.
extern "C" void iris(Pixel* frame,const Pixel* lane,const Pixel* defocus,int w,int h,float cx,float cy,float r,float u) {
    float px=w/1600.f;
    float front=r-312.f+1590.f*u;
    float blur=sm(u/.232f);
    for (int j=0;j<h;j++) {
        float y=(j+.5f)/px-cy;
        for(int i=0;i<w;i++){
            float x=(i+.5f)/px-cx;
            float d=sqrtf(x*x+y*y)*.92f-.076f*x+.015f*y;
            float f=sm((front-d+250.f)/500.f);
            int k=4*(j*w+i);
            float beam=4*f*(1-f);
            for (int c=0;c<3;c++){
                float light=(c==0?246:c==1?217:154);
                float a=ler(ler(lane[k+c],defocus[k+c],blur),frame[k+c],f);
                frame[k+c]=Pixel(clamp(.5f+ler(a,light,.32f*beam),0.f,255.f));
            }
        }
    }
}

extern "C" void blend(Pixel* frame,const Pixel* sharp,int w,int h,float blend) {
    for (int i=0;i<4*w*h;i++)frame[i]=Pixel(.5f+ler(sharp[i],frame[i],blend));
}
