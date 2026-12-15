import argparse, random, wave
from pathlib import Path
import numpy as np
import torch
from torch import nn
import mido
ROOT=Path(__file__).parent
NOTES=list(range(48,85)); VOCAB=len(NOTES); STEP=12

def write_midi(notes,path):
    mid=mido.MidiFile(); track=mido.MidiTrack(); mid.tracks.append(track); track.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(110)))
    for note in notes:
        track.append(mido.Message('note_on',note=int(note),velocity=75,time=0)); track.append(mido.Message('note_off',note=int(note),velocity=0,time=240))
    mid.save(path)

def seed_data(folder):
    # Original algorithmic study melodies, not recordings or copied songs.
    folder.mkdir(parents=True,exist_ok=True); rng=random.Random(19)
    for n in range(32):
        root=60+n%5; scale=[0,2,4,5,7,9,11,12]; melody=[]
        for bar in range(12):
            chord=[0,2,4,1][bar%4]; pattern=[0,2,4,2] if n%2==0 else [0,1,2,4]
            for k in pattern:
                idx=(chord+k)%8; pitch=root+scale[idx]+(12 if rng.random()<.08 else 0); melody.append(min(84,pitch))
        write_midi(melody,folder/f'study_{n:02d}.mid')

def read_midi(path):
    return [m.note for m in mido.merge_tracks(mido.MidiFile(path).tracks) if m.type=='note_on' and m.velocity>0 and m.note in NOTES]

class MelodyLSTM(nn.Module):
    def __init__(self):
        super().__init__(); self.embed=nn.Embedding(VOCAB,24); self.rnn=nn.LSTM(24,48,batch_first=True); self.out=nn.Linear(48,VOCAB)
    def forward(self,x): return self.out(self.rnn(self.embed(x))[0][:,-1])

def train(folder,epochs=12):
    torch.manual_seed(42); torch.set_num_threads(2); xs=[]; ys=[]
    for path in sorted(folder.glob('*.mid')):
        seq=[NOTES.index(n) for n in read_midi(path)]
        for i in range(len(seq)-STEP): xs.append(seq[i:i+STEP]); ys.append(seq[i+STEP])
    if not xs: raise ValueError('No MIDI sequences longer than 12 notes in dataset')
    x=torch.tensor(xs); y=torch.tensor(ys); model=MelodyLSTM(); optimizer=torch.optim.Adam(model.parameters(),lr=.012); lossfn=nn.CrossEntropyLoss(); history=[]
    for epoch in range(epochs):
        total=0.; model.train()
        for idx in torch.randperm(len(x)).split(64):
            optimizer.zero_grad(); loss=lossfn(model(x[idx]),y[idx]); loss.backward(); optimizer.step(); total+=loss.item()*len(idx)
        history.append(total/len(x)); print(f'Epoch {epoch+1}/{epochs}: loss {history[-1]:.4f}')
    return model,history

def generate(model,length=64,temperature=.8,seed=42):
    if not .1<=temperature<=2 or not 1<=length<=512: raise ValueError('temperature .1–2, length 1–512')
    torch.manual_seed(seed); model.eval(); seq=[NOTES.index(n) for n in [60,64,67,64]*3]; result=[]
    with torch.no_grad():
        for _ in range(length):
            logits=model(torch.tensor([seq[-STEP:]]))[0]/temperature; idx=int(torch.multinomial(torch.softmax(logits,dim=0),1)); seq.append(idx); result.append(NOTES[idx])
    return result

def write_wav(notes,path):
    rate=22050; length=int(rate*60/110/2); t=np.arange(length)/rate; envelope=np.minimum(t/.015,1)*np.exp(-5*t)*np.minimum((length-np.arange(length))/(rate*.035),1); samples=[]
    for n in notes:
        f=440*2**((n-69)/12); samples.append((np.sin(2*np.pi*f*t)+.22*np.sin(4*np.pi*f*t))*envelope*.35)
    pcm=(np.concatenate(samples)*32767).astype('<i2');
    with wave.open(str(path),'wb') as out: out.setnchannels(1); out.setsampwidth(2); out.setframerate(rate); out.writeframes(pcm.tobytes())

def main():
    p=argparse.ArgumentParser(); p.add_argument('--dataset',type=Path,default=ROOT/'dataset'); p.add_argument('--epochs',type=int,default=12); p.add_argument('--length',type=int,default=64); p.add_argument('--temperature',type=float,default=.8); p.add_argument('--seed',type=int,default=42); p.add_argument('--output',type=Path,default=ROOT/'outputs'); p.add_argument('--checkpoint',type=Path); args=p.parse_args(); args.output.mkdir(parents=True,exist_ok=True)
    if args.checkpoint:
        model=MelodyLSTM(); model.load_state_dict(torch.load(args.checkpoint,map_location='cpu',weights_only=True)); history=[]
    else:
        if args.dataset==ROOT/'dataset' and not list(args.dataset.glob('*.mid')): seed_data(args.dataset)
        if args.epochs<1: p.error('epochs must be positive')
        model,history=train(args.dataset,args.epochs); torch.save(model.state_dict(),args.output/'model.pt')
    notes=generate(model,args.length,args.temperature,args.seed); write_midi(notes,args.output/'melody.mid'); write_wav(notes,args.output/'melody.wav'); import json; (args.output/'run.json').write_text(json.dumps({'notes':notes,'loss':history},indent=2)); print('Saved MIDI, WAV and run metadata to',args.output)
if __name__=='__main__': main()
