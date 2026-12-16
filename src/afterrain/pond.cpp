#include "../noise.h"
#include <vector>
using namespace std;
// The submerged layer is refracted by the sum of waves of three sizes.
extern "C" void pond(unsigned char *p,int w,int h,float t) {
    static vector<unsigned char> tmp;
    tmp.assign(p,p+4*w*h);
    const float scale=1600.f/w;
    for(int j=0;j<h;j++){
        float y=j*scale, yy=y*.016, wave=sin(y*.035f+t*1.85f);
        for(int i=0;i<w;i++){
            float x=i*scale,u=x*.013;
            float m=noise(u+t*.3f,yy*.97f-t*.51f)-.5f;
            float v=noise(yy*1.3f+m+t*.37f,u*1.15f-.82f*m+.16f*t)-.5f;
            float b=noise(u*.65f-v*.6f+t*.175f,yy*.54f+m*.53f)-.5f;
            float a=noise(u*2.2f+.35f*v,yy*3.13f+t*.85f)-.5f;
            float dx=7*v+4*m+.5f*a,dy=6*m+2*b+wave*.49f+.85f*a;
            float X=clamp(i+dx/scale,0.f,float(w-1.001)),Y=clamp(j+dy/scale,0.f,float(h-1.001));
            int k=X,l=Y; X-=k;Y-=l;
            auto src=tmp.data()+4*(k+l*w);auto dest=p+4*(i+j*w);
            float caustic=1.f-sm(abs(b+.14f*v+.044f*a)*8.2f);
            float light=(caustic*19+sm(1.f-abs(m+v*.43f)*8.f)*16)*(.53f+v)+8*m+4*b;
            for(int c=0;c<3;c++){
                float n=ler(ler(src[c],src[c+4],X),ler(src[c+w*4],src[c+w*4+4],X),Y);
                dest[c]=(unsigned char)(clamp(n+light+.5f,0.f,255.f));
            }
        }
    }
}
