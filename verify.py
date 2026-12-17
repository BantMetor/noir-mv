import subprocess,json,numpy as np
from PIL import Image
f='NOIR.mp4'
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))
for s in meta['streams']:
 print({k:s.get(k) for k in ['codec_name','width','height','r_frame_rate','duration','nb_frames','bit_rate']})
def audio(name):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',name,'-map','0:a','-ar','11025','-ac','1','-f','f32le','-']),np.float32)
a,b=audio('base.ogg'),audio(f)
n=min(len(a),len(b))
print('Audio correlation',np.corrcoef(a[:n],b[:n])[0,1])
frames=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-xerror','-threads','5','-i',f,'-an','-vf','scale=160:90:flags=fast_bilinear','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(-1,90,160,3)
luma=frames.mean((1,2,3))
print(len(frames),'Range',luma.min(),luma.max(),'Low frames in body',np.where(luma[55:4220]<6)[0][:30])
sheet=Image.new('RGB',(960,540))
for i,j in enumerate([3,9,14,18,25,30,34,38,45,50,57,61,65,68,73,76,80,85,89,92,96,99,101,104,108,112,115,119,121,123,125,127,130,136,141,144]):
 sheet.paste(Image.fromarray(frames[j*30]),(160*(i%6),90*(i//6)))
sheet.save('check.jpg',quality=94)
