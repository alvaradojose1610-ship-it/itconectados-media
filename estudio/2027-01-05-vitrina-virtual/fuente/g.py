import torch,torchaudio as ta,subprocess,json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
m=C.from_pretrained(device='cpu')
F=["¿Y si tus clientes se prueban los lentes sin salir de su casa?",
"Esta es la vitrina virtual: las monturas de tu óptica, con foto y precio, en un solo enlace.",
"Tocan probar en vivo, encienden la cámara, y se ven con la montura puesta.",
"Giran la cara, y los lentes los siguen. Cambian de color con un toque.",
"¿Les gustó? La agregan al carrito y te escriben por WhatsApp.",
"Sin descargar nada. Vitrina virtual, de I T Conectados."]
from faster_whisper import WhisperModel
w=WhisperModel('small',device='cpu',compute_type='int8')
import sys
for i,t in list(enumerate(F)):
  for k in(0,):
    torch.manual_seed(100*i+k+5)
    x=m.generate(t,language_id='es',temperature=.6,exaggeration=.6,audio_prompt_path='/mnt/project-files/voz/voz-oficial-referencia.wav')
    f=f'r{i}_{k}.wav';ta.save(f,x,m.sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','rubberband=pitch=0.8909:formant=preserved,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',f'v{i}_{k}.wav'],check=True)
    s,_=w.transcribe(ta.functional.resample(*(lambda a:(a[0][0],a[1],16000))(ta.load(f'v{i}_{k}.wav'))).numpy(),language='es',word_timestamps=True);s=list(s)
    ws=[(q.word,round(q.start,2),round(q.end,2)) for z in s for q in z.words];json.dump(ws,open(f'v{i}_{k}.json','w'))
    print(i,k,round(x.shape[1]/m.sr,2),''.join(q[0] for q in ws),flush=True)
