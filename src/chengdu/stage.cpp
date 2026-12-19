// Small shaded triangle rasterizer for the stage. Camera looks along -Z.
// The texture describes pigment only. The relief is lit in camera space.
#include <cmath>
#include <algorithm>
#include <cstdint>
using namespace std;
struct Vec {
    float x,y,z;
    Vec operator-(Vec b)const{return {x-b.x,y-b.y,z-b.z};}
    Vec operator+(Vec b)const{return {x+b.x,y+b.y,z+b.z};}
    Vec operator*(float v)const{return {x*v,y*v,z*v};}
    Vec cross(Vec b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
    float dot(Vec b)const{return x*b.x+y*b.y+z*b.z;}
    Vec unit() const {return *this*(1.f/sqrtf(max(.000001f,dot(*this))));}
};
struct Color {uint8_t r,g,b,a;};
struct Node {Vec p;float u,v;};
struct Point {Vec p,n;float u,v;};
inline Vec col(Color p){return {float(p.r),float(p.g),float(p.b)};}
inline unsigned char ch(float v){return (unsigned char)clamp(v,0.f,255.f);}
// Integrate the narrow embroidered trim over its footprint at oblique angles.
inline Vec sample(const Color* tex,int tw,int th,float sx,float sy){
    sx=clamp(sx,0.f,tw-1.01f);
    sy=clamp(sy,0.f,th-1.01f);
    int ix=int(sx),iy=int(sy);
    float m=sx-ix,o=sy-iy;
    auto p=tex+iy*tw+ix;
    return (col(p[0])*(1-m)+col(p[1])*m)*(1-o)+(col(p[tw])*(1-m)+col(p[tw+1])*m)*o;
}
extern "C" void mesh(Color* dst,float* depth,int w,int h,float scale,float cx,float cy,
    const Node* a,int rows,int cols,const Color* tex,int tw,int th,int type,float light) {
    Point *b=new Point[rows*cols];
    for(int i=0;i<rows;i++)for(int j=0;j<cols;j++){
        int k=i*cols+j;
        Vec dx=a[k+(j<cols-1)].p-a[k-(j>0)].p;
        Vec dy=a[k+cols*(i<rows-1)].p-a[k-cols*(i>0)].p;
        Vec n=dx.cross(dy).unit(),p=a[k].p;
        float s=scale*(1710.f/(1780.f-p.z));
        b[k]={{cx+p.x*s,cy+p.y*s,p.z},n,clamp(a[k].u,0.f,1.f)*(tw-1.01f),clamp(a[k].v,0.f,1.f)*(th-1.01f)};
    }
    Vec key=Vec{-.53f+.20f*light,-.70f,.68f}.unit();
    Vec hilite=Vec{-.33f+.11f*light,-.43f,.86f}.unit();
    auto tri=[&](const Point& A,const Point& B,const Point& C){
        auto u=B.p-A.p,v=C.p-A.p;float delta=u.x*v.y-u.y*v.x;
        if(fabs(delta)<.00001f)return;
        int l=max(0,(int)min({A.p.x,B.p.x,C.p.x})), r=min(w-1,(int)max({A.p.x,B.p.x,C.p.x}));
        int t=max(0,(int)min({A.p.y,B.p.y,C.p.y})), d=min(h-1,(int)max({A.p.y,B.p.y,C.p.y}));
        float inv=1/delta;
        float uvx=(v.y*(B.u-A.u)-u.y*(C.u-A.u))*inv;
        float uwx=(v.y*(B.v-A.v)-u.y*(C.v-A.v))*inv;
        float uvy=(u.x*(C.u-A.u)-v.x*(B.u-A.u))*inv;
        float uwy=(u.x*(C.v-A.v)-v.x*(B.v-A.v))*inv;
        float lx=uvx*uvx+uwx*uwx,ly=uvy*uvy+uwy*uwy;
        float ux=lx>ly?uvx:uvy,uy=lx>ly?uwx:uwy;
        int ntex=type==3 ? clamp(int(sqrtf(max(lx,ly))+.23f),1,7) : 1;

        for(int y=t;y<=d;y++)for(int x=l;x<=r;x++){
            float dx=x+.5f-A.p.x,dy=y+.5f-A.p.y;
            float e=(dx*v.y-dy*v.x)*inv,f=(dy*u.x-dx*u.y)*inv,g=1-e-f;
            if(min({e,f,g})<-.00001f)continue;
            int k=y*w+x;
            float z=A.p.z*g+B.p.z*e+C.p.z*f;
            if(z<depth[k])continue;
            float sx=max(0.f,A.u*g+B.u*e+C.u*f),sy=max(0.f,A.v*g+B.v*e+C.v*f);
            int ix=int(sx),iy=int(sy);
            float m=sx-ix,o=sy-iy;
            auto p=tex+iy*tw+ix;
            if(p->a<50)continue;
            Vec pigment=(col(p[0])*(1-m)+col(p[1])*m)*(1-o)+(col(p[tw])*(1-m)+col(p[tw+1])*m)*o;
            if(ntex>1){
                pigment={0,0,0};
                for(int m=0;m<ntex;m++){
                    float j=(m+.5f)/ntex-.5f;
                    pigment=pigment+sample(tex,tw,th,sx+ux*j,sy+uy*j);
                }
                pigment=pigment*(1.f/ntex);
            }
            Vec n=(A.n*g+B.n*e+C.n*f).unit();
            if(n.z<0)n=n*(-1);
            float diff=max(-.35f,n.dot(key));
            float hot=clamp(n.dot(hilite),0.f,1.f);
            hot=hot*hot;hot*=hot;hot*=hot;hot*=hot;
            if(type==1 || type==2)hot*=hot;
            float rim=max(0.f,.69f*n.x-.64f*n.y+.13f*(1-n.z));
            rim=rim*rim*rim;
            float fade=type==1 ? .60f+.48f*diff : .53f+.57f*diff;
            float shadow=type==1?clamp((.106f*sy-1.f)*.019f+.665f,.52f,1.f):1.f;
            float spec=type==1 ? .19f : type==2 ? .3f : .069f;
            // Soft contact shadows in garment UV space. The near face of each
            // fold catches the key while recessed brocade stays dark.
            if(type>=3){
                float U=abs(2.f*sx/tw-1.f),V=sy/th;
                if(type==3){
                    float edge=V+.4f*(U/.18f)*(U/.18f)-.4f;
                    shadow=.62f+.38f*clamp(edge*7.f,0.f,1.f);
                    spec=.11f;
                }else if(type==4){
                    shadow=.54f+.35f*min(1.f,V*3);
                }else if(type==5){
                    shadow=.52f+.48f*clamp((V-.193f+.16f*U)*13.f,0.f,1.f);
                }else{
                    shadow=.45f+.55f*clamp((V-.52f+1.5f*U)*3.27f,0.f,1.f);
                }
            }
            Vec v={pigment.x*(fade+.043f),pigment.y*fade,pigment.z*(.21f+.79f*fade)};
            v=(v+Vec{255,214,149}*(hot*spec))*shadow+Vec{253,133,59}*(rim*.56f)+Vec{12,3,16}*(1-fade);
            dst[k]={ch(v.x),ch(v.y),ch(v.z),255};depth[k]=z;
        }
    };
    for(int i=0;i<rows-1;i++)for(int j=0;j<cols-1;j++){
        int n=i*cols+j;
        tri(b[n],b[n+1],b[n+cols+1]);tri(b[n],b[n+cols+1],b[n+cols]);
    }
    delete[] b;
}
