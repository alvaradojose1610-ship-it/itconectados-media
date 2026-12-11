# Voz clonada GRATIS con Chatterbox Multilingual (MIT). Instalar: venv + pip install chatterbox-tts "setuptools<81"; correr con HF_HUB_DISABLE_XET=1.
# Uso: python voz_clonada_gen.py referencia.wav carpeta_salida  (lee las frases de /tmp/rv/vo/meta.json)
import torchaudio as ta, json, sys, numpy as np, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu")
meta=json.load(open("/tmp/rv/vo/meta.json")); out=sys.argv[2]; d=[]
for i,t in enumerate(meta["lines"]):
    w=m.generate(t,language_id="es",audio_prompt_path=sys.argv[1]).squeeze(0).numpy()
    idx=np.where(np.abs(w)>0.01)[0]; w=w[max(0,idx[0]-800):idx[-1]+1600]
    sf.write(f"{out}/{i}.wav",w,m.sr); d.append(len(w)/m.sr)
meta["dur"]=d; meta["sr"]=m.sr; json.dump(meta,open(f"{out}/meta.json","w"),ensure_ascii=False); print(d,sum(d))
