// A reflection field driven by the same painted city and moving launch as the direct view.
// Coordinates in design units. The far bank is at y=934, scale is 1.2 pixels per unit.
#include <algorithm>
#include <cmath>
#include <cstdint>
using namespace std;
namespace {
constexpr int N=8192;
struct Table {
    float v[N];
    Table(){for(int j=0;j<N;++j)v[j]=sin(6.2831853f*j/N);}
    float operator()(float a) const {return v[(int(a*(N/6.2831853f)+131072.f))&(N-1)];}
} S;
struct Pixel { uint8_t r,g,b,a; };
struct RGB {
    float r,g,b;
    RGB operator+(RGB a)const{return {r+a.r,g+a.g,b+a.b};}
    RGB operator*(float k)const{return {r*k,g*k,b*k};}
};
inline RGB rgb(Pixel p){return {(float)p.r,(float)p.g,(float)p.b};}
inline RGB lerp(RGB a,RGB b,float w){return a*(1-w)+b*w;}
inline uint8_t to_u8(float x){return uint8_t(min(max(0.f,x),255.f)+.49f);}
inline Pixel pix(RGB c){return {to_u8(c.r),to_u8(c.g),to_u8(c.b),255};}
inline RGB sample(const Pixel *p,int w,int h,float x,float y) {
    x=clamp(x,.0f,w-1.01f);y=clamp(y,.0f,h-1.01f);
    int a=(int)x, b=(int)y; float f=x-a, g=y-b;
    p+=b*w+a;
    return lerp(lerp(rgb(p[0]),rgb(p[1]),f),lerp(rgb(p[w]),rgb(p[w+1]),f),g);
}
}
extern "C" void ripples(Pixel *dst,const Pixel* bank,int bw,int bh,int w,int h,float t,
                        const Pixel* hull,float bx,float by,float scale) {
    // Compress the ripple spacing towards the shore. The reflected arches stay connected to their piers.
    for(int j=0;j<h;j++){
        float y=(j+.5f)/1.2f, r=y*.001f;
        float wave=361.f*logf(1+y*.00277f);
        float depth=min(y*.004f,1.f);
        float a=wave*.224f+t*1.75f,b=wave*.501f-t*2.37f,c=wave*.091f-t*1.42f;
        float stretch=1+1.25f*r;
        float strength=min(y*.024f,1.f)*min(1.f,(1226.f-y)*.008f);
        float atm=1.f/(1+.94f*r+r*r*2.68f);
        RGB sea=lerp({11,63,81},{6,23,49},clamp(.08f+1.12f*r,0.f,1.f));
        float dim=clamp(.92f-1.28f*r+.3f*r*r,0.f,.89f);
        for(int i=0;i<w;i++){
            float x=(i+.5f)/1.2f-84.f;
            float q=S(c-x*.0101f),m=S(a+x*.0142f+.87f*q);
            float s=S(b-x*.0331f+1.52f*m),k=S(1.93f*b+.023f*x-q*1.73f+t*1.83f);
            float l=S(x*.007f-.052f*wave+.95f*t+q);
            float Y=(q*.7f+m*.74f+.38f*s+.16f*k+.31f*l)*strength;
            float X=(m*.9f-.57f*s+.3f*k+.74f*l)*strength;
            float dx=(1.6f+11.f*depth+6.f*r)*X;
            float dy=(2.45f+9.0f*depth+10.f*r)*Y;
            float glint=max(0.f,(s*.44f+.24f*k+.29f*m+.32f*q-.78f));
            glint=glint*glint;
            float level=clamp(dim+(.088f*m+.065f*s+.06f*k)*atm,0.f,.97f);
            RGB reflected=sample(bank,bw,bh,(x+114.f+dx)*1.4f,(934.f-.86f*y+dy)*1.4f);
            float sparkle=(1.f+.1f*m+.047f*s+.09f*l);
            RGB out=lerp(sea,reflected,level)*sparkle;
            // Warm caustics stretch into darker water on the line of the three arches.
            float pool=0;
            if(y<794){
                float v=(x+dx*.87f-450.f)/170.f;
                float u=abs(v-round(v));
                pool=.22f/(1+16*u*u)*depth;
                out=out+RGB{239,131,41}*((pool*atm)*(.59f+.31f*q+.17f*k+glint*6.f));
            }
            out=out+RGB{88,173,196}*(glint*(.2f+depth)*atm);
            if(hull && y>=by-2 && y<by+247 && x>bx-270 && x<bx+268){
                float u=(x-bx+dx*.58f)/scale+260.f;
                float v=220.f-((y-by)*.97f-dy*.59f)/scale;
                if(u>=0 && u<520 && v>=0 && v<223){
                    Pixel p=hull[(int)v*520+(int)u];
                    out=lerp(out,rgb(p),.67f*p.a/255.f);
                }
            }
            dst[i+j*w]=pix(out);
        }
    }
}
extern "C" void birdref(Pixel *dst,const Pixel *src,int w,int h,float t){
    for(int j=0;j<h;j++){
        float z=(h-j)*.11f;
        for(int i=0;i<w;i++){
            float a=S(t*2.3f+z+i*.013f),b=S(2.49f*z-3.61f*t-i*.018f+1.2f*a);
            int x=int(i+6.f*a+2.6f*b),y=int(j-1.8f*a+2.96f*b);
            Pixel p=src[clamp(x,0,w-1)+w*clamp(y,0,h-1)];
            p.a=to_u8(p.a*clamp(.70f+.16f*a+.19f*b,0.f,1.f));
            dst[i+j*w]=p;
        }
    }
}
