import os, subprocess, sys, urllib.request
import numpy as np
import librosa

BASE = 'https://huggingface.co/rhasspy/piper-voices/resolve/main'
VOICES = [
    ('en_US', 'ryan', 'high'),
    ('en_US', 'joe', 'medium'),
    ('en_US', 'hfc_male', 'medium'),
    ('en_US', 'john', 'medium'),
    ('en_US', 'bryce', 'medium'),
    ('en_US', 'norman', 'medium'),
    ('en_GB', 'northern_english_male', 'medium'),
    ('en_GB', 'alan', 'medium'),
]
TEXT = ('Long ago, in a village at the edge of the great forest, there lived an old man who knew every story the wind had ever told. '
        'Every evening the children gathered around his fire, and he would lower his voice and begin. '
        'Listen closely, he said, for this is the tale of the river that refused to run.')

os.makedirs('out', exist_ok=True)
os.makedirs('models', exist_ok=True)
rows = []
for lang, name, q in VOICES:
    vid = lang + '-' + name + '-' + q
    url = BASE + '/' + lang.split('_')[0] + '/' + lang + '/' + name + '/' + q + '/' + vid
    model = 'models/' + vid + '.onnx'
    try:
        for ext in ('.onnx', '.onnx.json'):
            urllib.request.urlretrieve(url + ext, 'models/' + vid + ext)
    except Exception as e:
        print('SKIP', vid, e)
        continue
    wav = 'out/' + vid + '.wav'
    r = subprocess.run([sys.executable, '-m', 'piper', '-m', model, '--length-scale', '1.15', '-f', wav, '--', TEXT], capture_output=True, text=True)
    if r.returncode != 0:
        print('FAIL', vid, r.stderr[-300:])
        continue
    y, sr = librosa.load(wav, sr=None)
    f0, _, _ = librosa.pyin(y, fmin=60, fmax=300, sr=sr)
    f = f0[~np.isnan(f0)]
    rows.append((vid, float(np.median(f)), sr, len(y) / sr))
    print(vid, rows[-1])

rows.sort(key=lambda r: r[1])
with open('out/results.md', 'w') as fh:
    fh.write('| Voice | Median pitch Hz | Sample rate | Seconds |\n|---|---|---|---|\n')
    for v, p, s, d in rows:
        fh.write('| %s | %.1f | %d | %.1f |\n' % (v, p, s, d))
print(open('out/results.md').read())
