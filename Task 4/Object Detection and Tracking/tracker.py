# SORT-style tracking: constant-velocity Kalman filter + IoU/Hungarian assignment.
import numpy as np
import cv2
from scipy.optimize import linear_sum_assignment

def iou(a,b):
    x=max(a[0],b[0]); y=max(a[1],b[1]); X=min(a[2],b[2]); Y=min(a[3],b[3]); inter=max(0,X-x)*max(0,Y-y)
    return inter/max(1e-9,(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter)
def measurement(box):
    x,y,X,Y=box; return np.array([(x+X)/2,(y+Y)/2,X-x,Y-y],np.float32).reshape(4,1)
def bbox(state):
    x,y,w,h=state[:4,0]; w=max(1,w); h=max(1,h); return np.array([x-w/2,y-h/2,x+w/2,y+h/2])
class Track:
    def __init__(self,det,ident):
        box,self.label,self.score=det; self.id=ident; self.missed=0; self.hits=1; self.filter=cv2.KalmanFilter(8,4)
        self.filter.transitionMatrix=np.eye(8,dtype=np.float32); self.filter.transitionMatrix[:4,4:]=np.eye(4,dtype=np.float32)
        self.filter.measurementMatrix=np.eye(4,8,dtype=np.float32); self.filter.processNoiseCov=np.eye(8,dtype=np.float32)*.05; self.filter.measurementNoiseCov=np.eye(4,dtype=np.float32)*2; self.filter.errorCovPost=np.eye(8,dtype=np.float32)*10; self.filter.statePost=np.vstack([measurement(box),np.zeros((4,1),np.float32)]); self.box=np.asarray(box)
    def predict(self): self.box=bbox(self.filter.predict()); self.missed+=1
    def update(self,det):
        box,self.label,self.score=det; self.box=bbox(self.filter.correct(measurement(box))); self.missed=0; self.hits+=1
class Sort:
    def __init__(self,max_age=15,iou_threshold=.25): self.tracks=[]; self.next_id=1; self.max_age=max_age; self.threshold=iou_threshold
    def update(self,dets):
        for t in self.tracks:t.predict()
        unmatched=set(range(len(dets)))
        if self.tracks and dets:
            similarity=np.array([[iou(t.box,d[0]) if t.label==d[1] else 0 for d in dets] for t in self.tracks]); rows,cols=linear_sum_assignment(1-similarity)
            for r,c in zip(rows,cols):
                if similarity[r,c]>=self.threshold:self.tracks[r].update(dets[c]); unmatched.discard(c)
        for j in sorted(unmatched):self.tracks.append(Track(dets[j],self.next_id));self.next_id+=1
        self.tracks=[t for t in self.tracks if t.missed<=self.max_age]
        return [t for t in self.tracks if t.missed==0]
