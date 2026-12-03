import shutil
f='/home/krremmenga/projects/p3-tutor/tutor/drafts/lesson-0001-gpus-and-transformers.html'
d=open(f).read()
def rep(a,b):
    global d
    assert a in d,a[:50]; d=d.replace(a,b)
rep('<p>The third option. Matrix-multiply outputs','<p>Its outputs are independent. Matrix-multiply outputs')
rep('<p>The third option: less compute, more memory.</p>','<p>It saves compute but costs memory that grows: less recomputation, more stored K and V.</p>')
rep('<p>The first option. Data parallelism speeds up','<p>Data parallelism. It speeds up')
rep('<p>The first option. Intensity 2','<p>Memory movement. Intensity 2')
rep('<p>The third option: half the bytes per number means half the memory traffic.</p>','<p>It halves the bytes that cross the memory pipe: half the bytes per number means half the memory traffic.</p>')
rep('<p>The second option: the N by N score table.</p>','<p>The full N by N table of attention scores.</p>')
rep('a 3x end-to-end training speedup on GPT-2.','a 3x speedup on GPT-2 at sequence length 1K.')
rep('https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/features/low_precision_training/introduction/introduction.html','https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html')
rep('NVIDIA Transformer Engine guide','NVIDIA mixed precision guide, on formats')
open(f,'w').write(d)
