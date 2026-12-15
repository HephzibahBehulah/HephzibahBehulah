"""Encode a silent original profile film from the reviewed local scene captures."""
import json,shutil,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]
B=R/'build';M=R/'media';M.mkdir(exist_ok=True)
def run(args):subprocess.run(args,check=True,stdout=subprocess.DEVNULL)
for i in range(4):
 run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(B/f'scene-{i}.png'),'-vf',"zoompan=z='min(1.0+on*0.0001,1.012)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1280x720:fps=24,fade=t=in:st=0:d=0.25,fade=t=out:st=4.75:d=0.25,format=yuv420p",'-frames:v','120','-c:v','libx264','-preset','medium','-crf','20','-an',str(B/f'clip-{i}.mp4')])
listing=B/'clips.txt';listing.write_text(''.join("file '"+str(B/f'clip-{i}.mp4')+"'\n" for i in range(4)))
run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-c','copy','-movflags','+faststart',str(M/'profile-intro.mp4')])
run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(M/'profile-intro.mp4'),'-filter_complex','fps=5,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',str(M/'profile-preview.gif')])
shutil.copyfile(B/'scene-0.png',M/'profile-poster.png')
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(M/'profile-intro.mp4')]))
assert abs(float(probe['format']['duration'])-20)<.1
v=probe['streams'][0];assert v['codec_name']=='h264' and v['width']==1280 and v['height']==720
assert len(probe['streams'])==1
print('Created original20-second1280×720 silent H264 film, animated preview and poster')
