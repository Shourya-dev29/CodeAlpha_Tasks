import argparse
from pathlib import Path
import cv2
from tracker import Sort

def draw(frame,tracks):
    h,w=frame.shape[:2]
    for t in tracks:
        x,y,X,Y=map(int,t.box); x=max(0,min(w-1,x)); X=max(0,min(w-1,X)); y=max(0,min(h-1,y)); Y=max(0,min(h-1,Y)); color=(80+37*t.id%160,230,120+71*t.id%120); label=f'{t.label} #{t.id} {t.score:.2f}'
        cv2.rectangle(frame,(x,y),(X,Y),color,2); cv2.rectangle(frame,(x,max(0,y-24)),(min(w-1,x+len(label)*10),y),color,-1); cv2.putText(frame,label,(x+3,max(15,y-7)),cv2.FONT_HERSHEY_SIMPLEX,.55,(15,20,25),2)
    return frame

def main():
    p=argparse.ArgumentParser(); p.add_argument('--source',default='0',help='webcam index or video filename'); p.add_argument('--model',default='yolo11n.pt'); p.add_argument('--confidence',type=float,default=.4); p.add_argument('--output',type=Path); p.add_argument('--headless',action='store_true'); args=p.parse_args()
    from ultralytics import YOLO
    model=YOLO(args.model); cap=cv2.VideoCapture(int(args.source) if args.source.isdecimal() else args.source)
    if not cap.isOpened(): raise SystemExit('Unable to open video source')
    tracker=Sort(); writer=None
    try:
        while True:
            ok,frame=cap.read()
            if not ok:break
            result=model.predict(frame,conf=args.confidence,verbose=False)[0]; dets=[]
            for box,score,cls in zip(result.boxes.xyxy.cpu().numpy(),result.boxes.conf.cpu().numpy(),result.boxes.cls.cpu().numpy()):dets.append((box,result.names[int(cls)],float(score)))
            tracks=tracker.update(dets); draw(frame,tracks); cv2.putText(frame,f'Active tracks: {len(tracks)}',(12,25),cv2.FONT_HERSHEY_SIMPLEX,.65,(255,255,255),2)
            if args.output:
                if writer is None:
                    args.output.parent.mkdir(parents=True,exist_ok=True); fps=cap.get(cv2.CAP_PROP_FPS) or 25; writer=cv2.VideoWriter(str(args.output),cv2.VideoWriter_fourcc(*'mp4v'),fps,(frame.shape[1],frame.shape[0]));
                    if not writer.isOpened():raise RuntimeError('Cannot open output video writer')
                writer.write(frame)
            if not args.headless:
                cv2.imshow('CodeAlpha | TrackVision',frame)
                if cv2.waitKey(1)&255==ord('q'):break
    finally:
        cap.release()
        if writer:writer.release()
        if not args.headless:cv2.destroyAllWindows()
if __name__=='__main__':main()
