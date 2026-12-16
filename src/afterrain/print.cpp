#include "../noise.h"
#include <vector>
using namespace std;
using byte4 = unsigned char;
// Downsample into a temporary negative. Repeated, separable box passes
// are used for optical defocus and a restrained highlight halo.
struct RGB {
    float r,g,b;
    RGB operator+(RGB o) const {return {r+o.r,g+o.g,b+o.b};}
    RGB operator-(RGB o) const {return {r-o.r,g-o.g,b-o.b};}
    RGB operator*(float v) const {return {r*v,g*v,b*v};}
};
static vector<RGB> d,buf;
static int W,H;
void curve(byte4* p, int w, int h,int grid, int rad, bool bloom) {
    W=w/grid; H=h/grid;
    d.resize(W*H);buf.resize(W*H);
    for (int y=0;y<H;y++) for(int x=0;x<W;x++){
        RGB a{};
        for (int v=0;v<grid;v++) for(int u=0;u<grid;u++){
            byte4* f=p+4*((y*grid+v)*w+grid*x+u);
            a=a+RGB{float(f[0]),float(f[1]),float(f[2])};
        }
        a=a*(1.f/(grid*grid));
        if(bloom) a=a*sm((a.r*.315f+a.g*.604f+a.b*.081f-142.f)/108.f);
        d[y*W+x]=a;
    }
    const float den=1.f/(rad*2+1);
    for (int iter=0;iter<3;iter++) {
        for (int row=0;row<H;row++){
            const RGB *a=d.data()+row*W; RGB sum=a[0]*float(rad+1);
            for(int i=1;i<=rad;i++)sum=sum+a[i];
            for(int col=0;col<W;col++){
                buf[row*W+col]=sum*den;
                sum=sum+a[min(W-1,col+rad+1)]-a[max(0,col-rad)];
            }
        }
        for (int col=0;col<W;col++){
            const RGB *a=buf.data()+col;RGB sum=a[0]*float(rad+1);
            for(int i=1;i<=rad;i++)sum=sum+a[i*W];
            for(int row=0;row<H;row++){
                d[row*W+col]=sum*den;
                sum=sum+a[min(H-1,row+rad+1)*W]-a[max(0,row-rad)*W];
            }
        }
    }
}
inline RGB sample(int x,int y,float sc){
    float u=clamp((x+.5f)*sc-.5f,0.f,W-1.0001f),v=clamp((y+.5f)*sc-.5f,0.f,H-1.0001f);
    int i=int(u),j=int(v); u-=i;v-=j;
    const RGB* a=d.data()+j*W+i;
    return (a[0]*(1-u)+a[1]*u)*(1-v)+(a[W]*(1-u)+a[W+1]*u)*v;
}
inline unsigned char val(float v){return (unsigned char)(clamp(v+.5f,0.f,255.f));}
extern "C" void blur(byte4* p, int w, int h,float radius){
    int g=radius>7?4:2;
    curve(p,w,h,g,max(1,int(radius/g+.5f)),false);
    for(int j=0;j<h;j++)for(int i=0;i<w;i++){
        RGB a=sample(i,j,1.f/g); byte4* f=p+4*(i+j*w);
        f[0]=val(a.r);f[1]=val(a.g);f[2]=val(a.b);
    }
}
// Compile each vignette separately to retain the film and cover renderers' rounding.
template<bool film> void printTone(byte4* p,int w,int h,int frame,float strength,float fade){
    static vector<float> fiber, vignette;
    // Portrait and landscape covers have the same pixel count but different row strides.
    static int cachedWidth=0, cachedHeight=0;
    if(cachedWidth!=w || cachedHeight!=h){
        cachedWidth=w;cachedHeight=h;
        fiber.resize(w*h);vignette.resize(w*h);
        for(int j=0;j<h;j++)for(int i=0;i<w;i++) {
            int k=i+j*w;float x=1600.f*i/w,y=1600.f*j/w;
            float a=x/800-1,b=(film ? y/450-1 : 2.f*j/h-1),s=a*a+b*b;
            vignette[k]=1.0f-.032f*s*s-.018f*s;
            fiber[k]= (rnd(i,j)-.5f)*10+(noise(x*.078f,y*.075f)-.5f)*5+(noise(x*.32f,y*.24f)-.5f)*9+(noise(x*.017f,y*.02f)-.5f)*5;
        }
    }
    curve(p,w,h,4,max(1,int(15*w/6400.f)),true);
    for(int j=0;j<h;j++) for(int i=0;i<w;i++){
        int k=i+j*w; byte4* f=p+4*k;
        RGB halo=sample(i,j,.25f)*strength;
        float lit=.212f*f[0]+.718f*f[1]+.07f*f[2];
        float l=lit/255.f, curve=(l-.5f)*l*(1-l)*44.f,grain=fiber[k]+(rnd(i+13*frame,j+31*frame)-.5f)*3.8f;
        grain=grain*(.55f+1.55f*l*(1-l))+curve;
        float col=lit*.056f;float v=vignette[k];
        f[0]=val((v*(1.056f*f[0]-col+halo.r*(1-f[0]*.00367f))+grain+1.2f)*fade);
        f[1]=val((v*(1.056f*f[1]-col+halo.g*(1-f[1]*.00387f))+grain+1.8f)*fade);
        f[2]=val((v*(1.056f*f[2]-col+halo.b*(1-f[2]*.00401f))+grain+3.f-3.f*l)*fade);
    }
}

extern "C" void tone(byte4* p,int w,int h,int frame,float strength,float fade){
    if(9*w==16*h) printTone<true>(p,w,h,frame,strength,fade);
    else printTone<false>(p,w,h,frame,strength,fade);
}
