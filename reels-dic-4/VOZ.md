# Voz oficial de los reels hablados (elegida por Jose el 11-dic-2026, opción 6)

Mujer adulta, acento venezolano, natural. Gasto cero. Se usa en TODOS los reels hablados de todos los sistemas.

Receta:
1. Referencia: `src/voz-oficial-referencia.wav` (Microsoft Edge es-VE-PaolaNeural leyendo un texto de 14 s; no hace falta regenerarla).
2. Chatterbox Multilingual (MIT, gratis, CPU): `language_id="es"`, `temperature=0.6`, `exaggeration=0.6`, `audio_prompt_path=voz-oficial-referencia.wav`. Instalar en venv: `pip install chatterbox-tts "setuptools<81"`; correr con `HF_HUB_DISABLE_XET=1`.
3. Bajar 2 semitonos con formantes: `ffmpeg -i in.wav -af "rubberband=pitch=0.8909:formant=preserved" out.wav`.
4. Hacer 2 tomas por frase y quedarse con la que Whisper transcribe bien. Evitar "stock" (decir "inventario"); escribir "QR" como "cu erre" en el texto que se lee.
5. Recortar silencios y montar con `src/reel_hablado_opticas.py` (voz + subtítulos + pantallas). Publicar con is_ai_generated=true.
