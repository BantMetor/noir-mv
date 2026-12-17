import numpy as np,moderngl as gl, math,random,subprocess,sys,time
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi,exp
R=random.Random(316); U=R.uniform
c=gl.create_standalone_context()
W,H=1920,1080
A=np.array
def unit(v):return v/np.linalg.norm(v)
mesh=[]
def tri(a,b,d,m,g=0):
 a,b,d=map(A,(a,b,d)); n=unit(np.cross(b-a,d-a))
 mesh.extend([(*p,*n,m,g) for p in (a,b,d)])
def quad(a,b,d,e,m,g=0):
 tri(a,b,d,m,g);tri(d,e,a,m,g)
def box(p,w,h,l,m,g=0,r=0,q=0):
 x=A([cos(r),sin(r),0])*w*.5;y=A([-sin(r),cos(r),0])*h*.5;z=A([0,0,l*.5])
 a,b,d,e,f,j,k,o=[p+i*x+v*y+t*z for t in (-1,1) for i,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 for face in [(a,b,d,e),(f,j,k,o),(a,b,j,f),(d,e,o,k),(a,e,o,f),(b,d,k,j)]:quad(*face,m,g)
def ring(rad,w,z,m,g,N=160,frac=1):
 for i in range(N):
  t=i*2*pi/N
  def pt(a,b):return (b*cos(a),b*sin(a),z)
  s=t+frac*2*pi/N
  quad(pt(t,rad),pt(s,rad),pt(s,rad+w),pt(t,rad+w),m,g)
# concentric astrolabe
for g,rad in enumerate([1.27,1.63,2.24,3.15,4.34,5.8],1):
 ring(rad,.045,0,2,g);ring(rad+.1,.012,.03,3,g)
 ring(rad-.07,.035,0,3,g,48,.72)
 for i in range(60):
  r=i*pi/30
  box(A([cos(r),sin(r),0])*rad,.32 if i%5==0 else .09,.038,.14,3 if i%5==0 else 1,g,r)
 for i in range(12):
  r=i*pi/6
  box(A([cos(r),sin(r),0])*(rad+.27),.4,.09,.22,2,g,r)
for i in range(380):
 r=U(0,6.283);l=U(.4,1.22)
 box(A([cos(r),sin(r),0])*l,U(.1,.5),U(.009,.046),U(.02,.35),R.choice([1,2,3,3]),7,r)
ring(.41,.035,.21,3,7)
# ruins
for i in range(260):
 x=U(4,31)*R.choice([-1,1]);z=U(-35,21);h=U(1,16)*min(abs(x)/10,1);w=U(.2,3)
 box([x,h/2-5,z],w,h,w,1,10,U(-.17,.17))
 box([x,h-5,z],.055,U(1,7),.055,1,10)
 for j in range(3):box([x+U(-.45,.45)*w,h-5,z+w*.51],.028,U(.2,3),.035,R.choice([2,3]),10)
for i in range(22):
 x=R.choice([-1,1])*U(4,14);z=U(-17,12);y=U(2,10)
 for j in range(40):
  def pt(k):return A([x*(1-k/55),y-4*sin(k*pi/40),z-k*.46])
  a,b=pt(j),pt(j+1);v=A([.024,.025,0])
  quad(a,b,b+v,a+v,1,10)
for i in range(300):
 x=U(-24,24);z=U(-27,22);h=U(.1,1.4) if abs(x)>2 else .04
 box([x,-5,z],U(.2,4),h,U(.2,4),1,10,U(-.15,.15))
# suspended obsidian
for i in range(980):
 x=U(-16,16);y=U(-12,12);z=U(-12,13)
 if x*x+y*y<6:continue
 a=A([x,y,z]);s=U(.02,1)**3+.01
 b=a+A([s*.38,s*.8,-s*.4]);d=a+A([-s*.17,s*.21,s*.3]);e=a+A([.16*s,-s,.1*s])
 for f in [(a,b,d),(a,e,d),(b,e,d),(a,b,e)]:tri(*f,R.choice([1,1,2,4]),11+i%9)
# cathedral
for j in range(32):
 z=14-j*3
 for i in range(16):
  r=i*pi/8
  box([5*cos(r),5*sin(r),z],U(.7,3),1.95,2.85,1,21,r)
  box([4.2*cos(r),4.2*sin(r),z],.16,.06,2.65,3 if i%4==0 else 2,21,r)
 ring(3.77,.04,z,3,21,64,.85)
 ring(3.8,.36,z,2,21,64,.96)
# hooded pilgrim
for side in [-1,1]:
 box([side*.16,-4.61,5],.14,.86,.16,1,23,side*.16)
 box([side*.21,-4.96,5],.18,.08,.34,1,23)
for i in range(32):
 def robe(k,j):
  r=k*pi/16
  y,w=[(-4.57,.53),(-3.63,.21),(-3.37,.29),(-3.31,.14),(-3.12,.207),(-2.94,.13),(-2.9,.015)][j]
  return (w*cos(r)-(.28+.09*sin(7*r) if j==0 else 0),y+(.13*cos(3*r) if j==0 else 0),5+w*sin(r))
 for j in range(6):quad(robe(i,j),robe(i+1,j),robe(i+1,j+1),robe(i,j+1),4 if j>=3 or i%9 else 2,23)
for i in range(65):
 def scarf(k):return A([-.1-k*.06,-3.32+.2*sin(k*.15)-k*.009,5+.14*sin(k*.25)])
 v=A([0,.13*(1-i/66),0]);a,b=scarf(i),scarf(i+1);quad(a,b,b+v,a+v,3,24)
for i in range(4900):
 p=A([U(-17,17),U(-10,12),U(-15,16)]);s=U(.004,.033)
 tri(p,p+[s,s*.6,0],p+[-s,s*1.7,0],3,30+i%8)
buf=c.buffer(A(mesh,'f4').tobytes())
common='''#version 330
uniform float t,b,h,k,p,roll,foc,flash,fade,title;
uniform vec3 eye;
uniform mat3 cam;
uniform int mode;
uniform sampler2D art,scene,blur,letters;
const vec3 gold=vec3(1,.49,.095),ink=vec3(.013,.019,.051),ice=vec3(.44,.72,.78);
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float hash(vec2 a){vec3 x=fract(a.xyx*.1031);x+=dot(x,x.yzx+33.33);return fract((x.x+x.y)*x.z);}
float noise(vec2 a){vec2 u=fract(a);u=u*u*(3.-2.*u);vec2 i=floor(a);return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);}
'''
vs=common+'''
in vec3 point,normal;
in float mat,g;
out vec3 n,pos;flat out float m;
void main(){
 vec3 a=point;n=normal;m=mat;
 bool city=mode==0||mode==3||mode==5;
 if((g==10.&&!city)||(g==21.&&mode!=2)||((g==23.||g==24.)&&!(mode==0||mode==5))||(g<8.&&(mode==3||mode==4||mode==5))||(g>=11.&&g<20.&&mode==5)){
 gl_Position=vec4(3,3,3,1);return;}
 if(g<=7.){
 float v=mod(g,2.)*2.-1.;
 mat2 r=rot(v*(t*(.12+g*.053)+k*.048));a.xy=r*a.xy;n.xy=r*n.xy;
 if(g<7.){
 float y=sin(t*.56+g)*(.17+.06*g);
 if(mode==1||mode==6)y*=2.;
 mat2 l=rot(y);a.yz=l*a.yz;n.yz=l*n.yz;
 a.z-=g*.17;
 if(t>102. && mode!=2){float burst=smoothstep(122.,127.55,t);a*=1.+burst*.86;a.z+=sin(g*7.+t)*burst*4.;}
 
 }else a.xy*=1.+.085*b;
 if(mode==2)a.z-=79.;
 }
 if(g>=11.&&g<20.){
 mat2 r=rot(t*(g-15.05)*.045);a.xy=r*a.xy;n.xy=r*n.xy;
 a.y+=sin(g+t*.64);a*=1.+.032*b; if(t>102. && mode!=2)a.z+=sin(t*1.6+g)*4.;
 if(mode==2)a.z-=34.;
 }
 if(g==24.||g==23.)a.y+=sin(t*5.+a.x*3.)*.13*max(0.,-a.x-.25);
 if(g>=30.){a.y=mod(a.y+t*(.6+.17*(g-30.)),22.)-11.;a.x+=sin(g+t);if(mode==2)a.z-=34.;}
 pos=a;vec3 q=cam*(a-eye);
 gl_Position=vec4(q.xy*vec2(.5625,1)*foc,q.z*1.001-.12,q.z);
}
'''
fs=common+'''
in vec3 n,pos;flat in float m;out vec4 color;
void main(){
 vec3 v=eye-pos;float d=length(v);v/=d;vec3 N=normalize(n);if(dot(N,v)<0.)N=-N;
 vec3 l=normalize(vec3(.45,.78,-.49));float lam=max(dot(l,N),0.);
 vec3 r=reflect(-v,N);
 float shine=pow(max(dot(r,l),0.),18.);
 float rim=pow(1.-abs(dot(v,N)),3.);
 vec3 metal=m==2.?vec3(.42,.23,.135):m==4.?vec3(.58,.54,.51):vec3(.064,.086,.145);
 float s=smoothstep(.41,.48,r.y)+.55*smoothstep(.95,1.,cos(r.y*11.+r.x*4.));
 vec3 a=metal*(.11+lam*.97+s*.6)+ice*rim*.28+shine*vec3(2,1.7,1);
 if(m==1. && mode!=1 && mode!=6){
 vec2 wall=vec2(pos.x+pos.z,pos.y);
 vec2 cell=fract(wall*vec2(5.,3.));
 float pattern=hash(floor(wall*vec2(5.,3.)));
 a*=.6+.47*pattern+.16*noise(wall*39.);
 if(cell.x>.84&&cell.y>.4&&pattern>.84)a+=gold*.55;
 if(cell.y>.95)a*=.43;
 }
 if(m==3.)a=gold*(1.24+b*1.75+h*.49);
 if(mode==6)a=a.bgr;
 float fog=1.-exp(-max(0.,d-7.)*(mode==2?.012:.039));
 vec3 mist=mode==5?vec3(.36,.44,.49):mode==0||mode==3?vec3(.26,.35,.44):ink;
 color=vec4(mix(a,mist,fog),1);
}
'''
screen='''#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}
'''
sky=common+'''
in vec2 uv;out vec4 color;
void main(){
 vec2 v=(uv*2.-1.)*vec2(1.77778,1);
 vec3 ray=normalize(vec3(v,foc)*cam);
 vec2 q=ray.xy/(.65+abs(ray.z)*.35);
 vec2 u=q*3.+vec2(.042*t,0);float f=noise(u)*.53+noise(u*2.4)*.28+noise(u*6.1)*.14+noise(u*17.)*.05;
 float sun=length(q-vec2(.29,.32));
 vec3 a=mix(ink,vec3(.47,.61,.69),smoothstep(.13,.85,f-q.y*.29))+.24*vec3(1,.8,.61)/(.16+sun*1.8);
 a*=mode==0?.38:.72; if(ray.y<0.&&mode!=4){
 vec3 land=eye+ray*(-5.-eye.y)/ray.y;
 float w=noise(land.xz*vec2(1.,12.)+t*.46);
 a=mix(ink+ice*.09*w+gold*.28*exp(-abs(land.x)*.8)*w, a,smoothstep(9.,70.,length(land)));
 }
 if(mode==1||mode==2||mode==6)a=ink*.39+ice*.18*f*f+gold*.13*exp(-length(q)*3.);
 if(mode==5||mode==4){
 vec2 j=(eye.xy+ray.xy*(-9.-eye.z)/min(ray.z,-.01));
 vec2 st=mode==5?j/25.+vec2(.468,.506):j/19.+vec2(.405,.54);
 vec3 pic=texture(art,vec2(st.x,1.-st.y)).rgb;
 float mask=mode==5?1.-smoothstep(.295,.36,length((st-vec2(.51,.60))*vec2(1,.86))):1.;
 float dist=length((st-vec2(.404,.539))*vec2(1.,1.1));
 pic+=gold*(.25+1.7*b+.38*h)*exp(-30.*dist);
 a=mix(a,pic*pic*.79,mask);
 }
 color=vec4(a,1);
}
'''
post=common+'''
in vec2 uv;out vec4 color;
void main(){
 vec2 v=uv-.5;float r=dot(v,v);
 vec2 u=uv+v*(r*.046-.016*k);
 float grain=hash(gl_FragCoord.xy+t*51.);
 float cut=hash(vec2(floor(uv.y*37.),floor(t*26.)));
 if(cut>.89)u.x+=(cut-.94)*flash*.7;
 vec2 off=v*(.002+.006*r+.011*flash);
 vec3 a=vec3(texture(scene,u+off).r,texture(scene,u).g,texture(scene,u-off).b);
 vec3 glow=vec3(0);
 for(int i=0;i<8;i++){
 vec2 dir=vec2(cos(float(i)*2.4),sin(float(i)*2.4));
 glow+=textureLod(scene,u+dir*.006,3.).rgb+textureLod(scene,u+dir*.022,5.).rgb*.78;
 }
 a+=max(glow/14.24-.12,0.)*.68;
 a+=flash*vec3(.37,.26,.16);
 a*=1.04-1.14*r;
 a=pow(max(vec3(0),(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14)),vec3(.62));
 a=mix(a,vec3(.995,.94,.79),texture(letters,uv).r*title);
 a+=(grain-.5)*.061;
 if(abs(v.y)>.418)a=vec3(.006);
 color=vec4(a*fade,1);
}
'''
def prog(v,f):return c.program(vertex_shader=v,fragment_shader=f)
P,S,F=prog(vs,fs),prog(screen,sky),prog(screen,post)
model=c.vertex_array(P,[(buf,'3f 3f f f','point','normal','mat','g')])
back=c.vertex_array(S,[]);final=c.vertex_array(F,[])
im=Image.open('base.jpg').convert('RGB')
art=c.texture(im.size,3,im.tobytes());art.repeat_x=art.repeat_y=False;art.build_mipmaps()
im=Image.new('L',(W,H));draw=ImageDraw.Draw(im)
for string,size,y in [('N  O  I  R',172,512),('A  V  A  N  S',31,655)]:
 draw.text((1360,y),string,font=ImageFont.truetype('C:/Windows/Fonts/times.ttf',size),anchor='mm',fill=255)
letters=c.texture(im.size,1,im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
tex=c.texture((W,H),4,dtype='f2');tex.repeat_x=tex.repeat_y=False
fb=c.framebuffer([tex],c.depth_renderbuffer((W,H)));out=c.simple_framebuffer((W,H))
S['art']=0;F['scene']=1;F['letters']=2
T,*E=np.load('music.npy')
# beat, stage, start/end azimuth elevation radius, target height, roll, lens
shots=[
(0,4,-.09,.07,.01,-.04,2,9,0,.04,1.7),
(20,5,-.08,.065,-.11,-.08,15,12,-1.15,0,1.55),
(32,5,.06,-.04,-.13,-.08,9,7,-2.25,-.08,1.6),
(40,0,-.27,.32,-.14,-.06,16,10,-1,.14,1.5),
(56,1,.92,-.25,.18,.01,6,10,0,-.7,1.63),
(68,3,-.32,.29,-.22,.31,15,6,0,.42,1.4),
(76,1,-1.22,.06,-.16,.09,9,2,0,1.55,1.35),
(84,4,.02,-.09,.025,-.015,6,8.5,0,-.06,1.52),
(100,5,.14,.01,-.14,-.11,13,16,-1.,.03,1.75),
(116,0,.23,-.08,-.12,-.1,8,14,-1.75,-.08,1.5),
(132,1,-.68,.56,.22,-.35,12,6,0,.8,1.62),
(144,2,0,0,0,0,12,-48,0,-1.65,1.2),
(160,6,.82,-.67,.22,.05,5,11,0,1.25,1.45),
(172,4,0,0,0,0,10,1.1,0,.45,1.7),
(176,2,0,0,0,0,12,-72,0,3.14,1.15),
(192,1,.12,1.85,.22,-.38,5,9,0,-1.4,1.6),
(200,0,-.35,.1,.18,-.15,16,9,-1,.4,1.25),
(208,6,-1.3,.71,-.2,.22,8,4,0,1.7,1.45),
(216,2,0,0,0,0,-10,-74,0,-3.14,1.42),
(224,3,.29,-.33,.4,-.18,12,8,-.7,-.88,1.27),
(232,1,-.75,.25,.2,.0,9,1.6,0,.88,1.52),
(238,4,0,.05,0,.02,3,8,0,-.05,1.6),
(244,0,.21,-.26,-.16,.06,9,17,-1,.31,1.54),
(252,6,1.22,-.42,.34,-.52,7,9,0,-1.25,1.5),
(260,2,0,0,0,0,14,-73,0,4.7,1.21),
(276,1,-1.1,1.15,-.31,.26,6,5,0,-1.5,1.34),
(284,5,-.12,.05,-.12,-.13,13,8,-2,.1,1.45),
(288,6,.22,-.56,-.17,.18,4,7,0,.8,1.24),
(292,0,-.19,.17,.13,-.14,16,10,-1,-.28,1.3),
(296,1,.48,0,.33,0,10,.7,0,2.34,1.6),
(304,4,0,.02,0,0,2,10,0,-.03,1.68),
(320,5,.02,-.08,-.11,-.13,10,16,-1.4,.025,1.5),
(340,4,0,0,0,0,8,7,0,0,1.6),(350,)]
def sat(x):return max(0,min(1,x))
def render(t):
 beat=t*143/60
 i=max(j for j,s in enumerate(shots) if s[0]<=beat)
 start,mode,a,d,e,f,r,s,y,roll,lens=shots[i]
 z=beat-start;p=z/(shots[i+1][0]-start)
 b,mid,h=[float(v[max(0,int(t*200.45)-9):int(t*200.45)+3].mean()) for v in E]
 k=exp(-5*(beat%1))*min(1,b*1.6+mid*.55)
 flash=exp(-5*z) if i else 0
 ang=a+(d-a)*p;el=e+(f-e)*p;rad=r+(s-r)*p
 target=A([0.,y,-9. if mode==4 else 0.])
 eye=target+rad*A([sin(ang)*cos(el),sin(el),cos(ang)*cos(el)])
 if mode==2:
  eye=A([.78*sin(t*2),.54*cos(t*2.5),rad]);target=A([0.,0.,rad-9])
 forward=unit(target-eye);right=unit(np.cross(forward,[0,1,0]));up=np.cross(right,forward)
 theta=roll*(p-.38)+.018*h*sin(t*19)
 cam=A([right*cos(theta)+up*sin(theta),up*cos(theta)-right*sin(theta),forward])
 args=dict(t=t,mode=mode,b=b,h=h,k=k,eye=tuple(eye),cam=tuple(cam.T.flatten()),foc=lens*(1+.038*k),flash=flash,fade=min(sat(t*.7),sat((143.65-t)*.47)),title=min(sat((beat-5)/3),sat((19-beat)/3)))
 for program in (P,S,F):
  for name,val in args.items():
   if name in program:program[name].value=val
 fb.use();fb.clear();c.disable(gl.DEPTH_TEST);art.use(0);back.render(vertices=3)
 c.enable(gl.DEPTH_TEST);model.render()
 c.disable(gl.DEPTH_TEST);out.use();tex.build_mipmaps(0,5);tex.use(1);letters.use(2);final.render(vertices=3)
 return out.read(components=3,alignment=1)
def still(t):return Image.frombytes('RGB',(W,H),render(t)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
if len(sys.argv)==1:
 still(10).save('hero.jpg',quality=96)
 sheet=Image.new('RGB',(1200,900))
 for i,t in enumerate([4,10,15,19,25,31,36,53,64,70,76,82,87,98,118,139]):
  sheet.paste(still(t).resize((300,169)),(300*(i%4),169*(i//4)))
 sheet.crop((0,0,1200,676)).save('proof.jpg',quality=93)
else:
 fps=30
 proc=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {fps} -i - -i base.ogg -map 0:v -map 1:a -vf vflip,format=yuv420p -c:v libx264 -preset veryfast -crf 16 -threads 5 -c:a aac -b:a 320k -movflags +faststart NOIR.mp4',stdin=subprocess.PIPE)
 begin=time.time()
 for i in range(math.ceil(145.77*fps)):
  proc.stdin.write(render(i/fps))
  if i%90==0:print(i,time.time()-begin,flush=True)
 proc.stdin.close();sys.exit(proc.wait())
