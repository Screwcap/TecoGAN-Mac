#!/usr/bin/env python3
"""TecoGAN Mac: validated non-AI video pipeline and Mac compatibility diagnostics.

This does NOT implement or claim TecoGAN model inference.
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path


def run(cmd):
    subprocess.run(cmd, check=True)


def probe(file):
    p = subprocess.run(['ffprobe','-v','error','-show_entries',
        'format=duration:stream=index,codec_type,codec_name,width,height,avg_frame_rate',
        '-of','json',str(file)],check=True,capture_output=True,text=True)
    return json.loads(p.stdout)


def diagnostic():
    import platform
    print(f'Platform: {platform.platform()}')
    print(f'Architecture: {platform.machine()}')
    for name in ['ffmpeg','ffprobe']:
        print(f'{name}: {shutil.which(name) or "NOT FOUND (brew install ffmpeg)"}')
    try:
        import torch
        print(f'PyTorch: {torch.__version__}')
        print(f'MPS built: {torch.backends.mps.is_built()}')
        print(f'MPS available: {torch.backends.mps.is_available()}')
        if torch.backends.mps.is_available():
            x = torch.ones(2,device='mps'); print(f'MPS tensor test: {x.sum().item()}')
    except ImportError:
        print('PyTorch: not installed (needed later for model compatibility testing)')
    print('Note: MPS support does not prove TecoGAN itself can run.')


def main():
    p=argparse.ArgumentParser(description='Video-processing baseline for TecoGAN Mac. Not AI super-resolution.')
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('doctor',help='Check FFmpeg, Python and Apple GPU support')
    i=sub.add_parser('info',help='Inspect a video')
    i.add_argument('input',type=Path)
    b=sub.add_parser('baseline',help='Export 2x/4x bicubic/Lanczos NON-AI upscaling reference')
    b.add_argument('input',type=Path)
    b.add_argument('output',type=Path)
    b.add_argument('--scale',type=int,choices=[2,4],default=2)
    b.add_argument('--seconds',type=float,default=None,help='Limit processing time for short tests')
    args=p.parse_args()
    if args.command=='doctor':diagnostic();return
    if not args.input.exists():p.error(f'Input does not exist: {args.input}')
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        p.error('FFmpeg tools missing: on Mac install with brew install ffmpeg')
    if args.command=='info':print(json.dumps(probe(args.input),indent=2));return
    if args.input.resolve()==args.output.resolve():p.error('Input and output must be different')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    cmd=['ffmpeg','-hide_banner','-y','-i',str(args.input)]
    if args.seconds is not None:cmd+=['-t',str(args.seconds)]
    cmd+=['-map','0:v:0','-map','0:a?','-vf',f'scale=iw*{args.scale}:ih*{args.scale}:flags=lanczos',
          '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',
          '-c:a','aac','-b:a','160k','-movflags','+faststart',str(args.output)]
    print('Running non-AI Lanczos baseline upscaling. NOT TecoGAN inference.',flush=True)
    run(cmd)
    print(f'Wrote: {args.output}',flush=True)

if __name__=='__main__':main()
