#include "../noise.h"

// Blend the outgoing and incoming painted frames at their actual exposure times.
// The front-to-back delays are broad enough to avoid a visible wipe edge.
extern "C" void match(unsigned char *a, unsigned char *b, int w, int h, float t, int scene) {
    for(int j=0;j<h;++j) {
        float y=(j+.5f)/h;
        for(int i=0;i<w;++i){
            float x=(i+.5f)/w;
            int p=4*(j*w+i);
            float u=x-.50f, v=y-.47f;
            float ra=sqrtf(3.16f*u*u+v*v);
            float delta=0, light=0;
            switch(scene) {
                case 1: delta=(y-.44f)*.31f; break; // lake reflections and wet stones
                case 2: delta=(.52f-y)*.39f; break; // reveal the far side of the lane
                case 3: delta=(.48f-x)*.48f; break; // move with the willow
                case 4: delta=(x-.39f)*.40f; light=5; break;
                case 5: delta=(y-.40f)*.34f; break; // tea table
                case 6: delta=(.43f-ra)*.90f; light=3; break; // cup to pond
                case 7: delta=(y-.46f)*.53f; break; // stand up among the leaves
                case 8: delta=(.42f-y)*.40f; light=7; break;
                case 9: delta=(.52f-y)*.32f; break;
                case 10:delta=(y-.45f)*.27f; break; // full moon into sun
                case 11:delta=(.58f-y)*.64f;break; // pass behind the crest
                case 12:delta=(x-.58f)*.49f;break; // dusk
                case 13:delta=(.46f-y)*.18f;break;
                case 14:delta=(.41f-y)*.32f;break;
                default: break;
            }
            float ya=(a[p]+2*a[p+1]+a[p+2])*(.25f/255);
            float yb=(b[p]+2*b[p+1]+b[p+2])*(.25f/255);
            // Let foliage, lit lamps and patches of sunlight cross the edit at
            // slightly different times, without adding a moving texture overlay.
            float k=sm(t+4.f*t*(1.f-t)*(delta+.09f*(yb-ya)));
            float m=4.f*k*(1.f-k);
            for(int c=0;c<3;++c){
                float x0=a[p+c],x1=b[p+c];
                float val=ler(x0,x1,k)+m*(light*(1.f-c*.21f)+.00045f*(x0-x1)*(x0-x1));
                a[p+c]=(unsigned char)std::min(255.f,val+.5f);
            }
        }
    }
}

// Orthographic projection of a paper cone. Solve for the visible point on
// the radial rib, so the same painted silk stays registered as the camera tips.
// Inputs: premultiplied RGBA canopy on clear ground, then the opaque lane.
extern "C" void parasol(const uint8_t *src, int size, uint8_t *im, int w, int h,
                        float cx, float cy, float radius, float pitch, float roll,
                        float spin, float height) {
    const float cr = cosf(roll), sr = sinf(roll), ct = cosf(pitch);
    const float slope = height * sinf(pitch);
    const float d = ct*ct - slope*slope;
    const float u0 = size*.5f - .5f;
    const float cs = cosf(spin)*size*(461.f/960.f);
    const float ss = sinf(spin)*size*(461.f/960.f);
    const float inv = 1.f/radius;
    const int stride = 4*size;
    const float spread = radius*1.20f + 2.f;
    int left = std::max(0, int(cx-spread)), right=std::min(w,int(cx+spread));
    for (int j=std::max(0,int(cy-spread)); j<std::min(h,int(cy+spread)); ++j) {
        for (int i=left; i<right; ++i) {
            float u = ((i+.5f-cx)*cr+(j+.5f-cy)*sr)*inv;
            float y = ((j+.5f-cy)*cr-(i+.5f-cx)*sr)*inv;
            if (fabsf(u)>1.018f || (d<=0 && y<=0)) continue;
            float disc = y*y+d*u*u;
            if (disc<0) continue;
            float k = slope*sqrtf(disc);
            // Rationalize when pitch is close to the silhouette angle.
            float v = y>0 ? (y*y-slope*slope*u*u) / std::max(1e-8f,ct*y+k)
                          : (y*ct-k) / std::max(1e-8f,d);
            float r2 = u*u+v*v;
            if (r2>1.036f) continue;
            float tx=u0+cs*u+ss*v, ty=u0+cs*v-ss*u;
            int l=int(tx), m=int(ty);
            if(l<0 || m<0 || l+1>=size || m+1>=size) continue;
            const uint8_t *p = src + m*stride + l*4;
            float fx=tx-l, fy=ty-m;
            auto sample=[&](int c){
                return ler(ler(p[c],p[c+4],fx), ler(p[stride+c],p[stride+4+c],fx),fy);
            };
            float a=sample(3)/255.f;
            if (a<.001f) continue;
            // A warm edge turns away from the light as we dip below the high point.
            float light=1.f-.125f*sinf(pitch)*(.47f+.53f*u)*r2;
            uint8_t *dst=im+(j*w+i)*4;
            for(int c=0;c<3;++c)
                dst[c]=uint8_t(std::min(255.f,sample(c)*light+(1-a)*dst[c]+.5f));
        }
    }
}
