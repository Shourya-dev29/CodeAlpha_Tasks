# Synthetic detection inputs test SORT separately from the untested YOLO runtime.
from pathlib import Path
import cv2, numpy as np
from tracker import Sort
from detect import draw
ROOT=Path(__file__).parent; tracker=Sort(); frames=[]; ids=[]
for i in range(60):
    frame=np.full((360,640,3),(36,30,22),np.uint8)
    for x in range(0,640,40):cv2.line(frame,(x,0),(x,360),(52,46,38),1)
    for y in range(0,360,40):cv2.line(frame,(0,y),(640,y),(52,46,38),1)
    a=[65+i*4,85,125+i*4,175]; b=[495-i*3,220,575-i*3,270]
    cv2.rectangle(frame,tuple(a[:2]),tuple(a[2:]),(150,95,55),-1); cv2.rectangle(frame,tuple(b[:2]),tuple(b[2:]),(75,105,155),-1)
    tracks=tracker.update([(a,'shape A',1.),(b,'shape B',1.)]); ids.append(tuple(t.id for t in tracks)); draw(frame,tracks); cv2.putText(frame,'SYNTHETIC TRACKER TEST - NOT YOLO',(15,25),cv2.FONT_HERSHEY_SIMPLEX,.55,(255,255,255),1); frames.append(frame)
assert all(x==(1,2) for x in ids),ids
cv2.imwrite(str(ROOT/'assets'/'tracking-test.png'),frames[30]);
from PIL import Image
images=[Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)) for f in frames[::2]]; images[0].save(ROOT/'assets'/'tracking-test.gif',save_all=True,append_images=images[1:],duration=90,loop=0)
print('PASS: two persistent IDs across 60 frames')
