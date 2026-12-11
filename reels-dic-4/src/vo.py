from kokoro_onnx import Kokoro
import soundfile as sf, numpy as np, json
k=Kokoro("/tmp/tts/kokoro-v1.0.onnx","/tmp/tts/voices-v1.0.bin")
L=["¿Tu óptica todavía vive en un cuaderno?",
"Mira esto. Abres el sistema y ves tu día completo: lo vendido, lo cobrado y lo que te deben.",
"Cada paciente, con sus compras y lo que debe, a un clic.",
"Tus monturas, con el stock real y etiquetas con código QR.",
"Y cada venta te dice si ya está pagada o pendiente.",
"Tu óptica, en una sola pantalla. Comenta ÓPTICA, y te lo mostramos en quince minutos."]
d=[]
for i,t in enumerate(L):
    s,sr=k.create(t,voice="ef_dora",speed=1.08,lang="es")
    # trim silence
    idx=np.where(np.abs(s)>0.01)[0]; s=s[max(0,idx[0]-800):idx[-1]+1600]
    sf.write(f"/tmp/rv/vo/{i}.wav",s,sr); d.append(len(s)/sr)
json.dump({"lines":L,"dur":d,"sr":sr},open("/tmp/rv/vo/meta.json","w"),ensure_ascii=False)
print(d,sum(d))
