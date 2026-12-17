from pathlib import Path
code=Path('noir.py').read_text().split('if len(sys.argv)==1:')[0]
code=code.replace('if(abs(v.y)>.418)a=vec3(.006);','').replace('1360,y','504,y').replace('172,512','214,495').replace('31,655','42,665').replace('a=mix(a,vec3(.995', 'a*=.14+.86*smoothstep(.1,.62,uv.x);a=mix(a,vec3(.995').replace('min(sat((beat-5)/3),sat((19-beat)/3))','1.').replace('vec2 v=(uv*2.-1.)','vec2 v=((uv-vec2(.19,0))*2.-1.)').replace('q.xy*vec2(.5625,1)*foc','q.xy*vec2(.5625,1)*foc+vec2(.38*q.z,0.)')
exec(code)
for j,t0 in enumerate([10.5,25.2,5.1]):
 im=still(t0)
 im.save(f'Cover-{j+1}.jpg',quality=94,subsampling=0)
 im.resize((480,270)).save(f'thumb{j}.jpg',quality=90)
