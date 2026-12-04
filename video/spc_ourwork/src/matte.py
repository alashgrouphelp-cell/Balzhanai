import onnxruntime as ort, numpy as np, sys, glob
from PIL import Image
M='/root/.cache/huggingface/hub/models--Xenova--modnet/snapshots/fa2fa546052fba4c08921230a26cc69a333fca12/onnx/model.onnx'
sess=ort.InferenceSession(M,providers=['CPUExecutionProvider']); inp=sess.get_inputs()[0].name
def matte(im):
    w,h=im.size; x=np.asarray(im.convert('RGB').resize((512,896),Image.BILINEAR),np.float32)/127.5-1
    x=x.transpose(2,0,1)[None]; m=sess.run(None,{inp:x})[0][0,0]
    return Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).resize((w,h),Image.BILINEAR)
if __name__=='__main__':
    for a in sys.argv[1:]:
        im=Image.open(a).convert('RGB'); m=matte(im); im.putalpha(m); im.save(a.replace('.png','_cut.png'))
