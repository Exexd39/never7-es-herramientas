import sys,os
sys.path.insert(0,os.path.join(os.getcwd(),'py-src'))
import translation_preproc as tp, r11
lines=[l for l in r11.readlines_utf8_crop_crlf(sys.argv[1]) if not l.startswith('//')]
b=tp.loadTlBuckets(lines); n=(len(open(sys.argv[2],'rb').read().split(b'\n'))-4)//3
sys.exit(0 if n==len(b) else 1)
