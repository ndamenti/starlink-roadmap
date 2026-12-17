"""Assemble the seams short (same method as assemble.py): scene clips + 1 s bridges, narration with matching gaps, loudness-normalised, faded.
Run: python3 /home/claude/v2/assemble.py            -> /home/claude/v2/adjacent-spectrum-explainer.mp4
     python3 /home/claude/v2/assemble.py s6 s7      -> pilot of just those scenes
Also prints the VIDEO_CHAPTERS array for index.html.
"""
import sys, json, subprocess, os
import soundfile as sf, numpy as np
D="/home/claude/v2"; ORDER=["e1","e2","e3","e4","e5","e6"]
TITLES={"e1":"The question","e2":"Fences, not gaps","e3":"Hardened edges & the one accident","e4":"Satellites: the cap on the ground — and the UK","e5":"800 MHz & public safety","e6":"Three things follow"}
scenes=sys.argv[1:] or ORDER; outname=D+("/adjacent-spectrum-explainer.mp4" if not sys.argv[1:] else "/pilot-e-"+"-".join(scenes)+".mp4")
GAP=1.0; sr=24000
# bridge clip: 1 s of background
subprocess.run(f"ffmpeg -v error -y -f lavfi -i color=c=0x070b14:s=1920x1080:r=30 -t {GAP} -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p {D}/clips/gap.mp4",shell=True,check=True)
lines=[]; au=[]; t=0.0; chapters=[]
for i,s in enumerate(scenes):
    vdur=float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {D}/clips/{s}.mp4",shell=True))
    a,_=sf.read(f"{D}/vo_{s}.wav")
    # pad/trim audio to the clip length so sync stays frame-exact
    n=int(round(vdur*sr)); a=np.pad(a,(0,max(0,n-len(a))))[:n]
    chapters.append((t,TITLES[s])); lines.append(f"file '{D}/clips/{s}.mp4'"); au.append(a); t+=vdur
    if i<len(scenes)-1: lines.append(f"file '{D}/clips/gap.mp4'"); au.append(np.zeros(int(sr*GAP))); t+=GAP
open(f"{D}/concat_e.txt","w").write("\n".join(lines)+"\n"); full=np.concatenate(au); sf.write(f"{D}/full_e.wav",full,sr)
subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i {D}/concat_e.txt -c copy {D}/silent_full_e.mp4",shell=True,check=True)
subprocess.run(f'ffmpeg -v error -y -i {D}/silent_full_e.mp4 -i {D}/full_e.wav -filter_complex "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.5,afade=t=out:st={t-1.2:.2f}:d=1.2[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart {outname}',shell=True,check=True)
print(subprocess.check_output(f"ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 {outname}",shell=True).decode())
print("const SEAMS_CHAPTERS = [")
for tc,ttl in chapters: print(f'  ["{int(tc//60)}:{int(tc%60):02d}", {tc:.1f}, "{ttl}"],')
print("];")
