from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import sys,numpy as np
def isle(a,b):
    i=Image.open(a).convert("RGB"); w=i.width
    p=i.point(lambda v:max(0,v-150)*2); g=p.filter(ImageFilter.GaussianBlur(w*.03)); i=ImageChops.screen(i,ImageEnhance.Brightness(g).enhance(.55))
    r=np.random.default_rng(3).normal(0,5,(i.height,i.width,1)).astype(np.int16); x=np.clip(np.asarray(i).astype(np.int16)+r,0,255).astype(np.uint8)
    Image.fromarray(x).save(b,quality=93)
if __name__=="__main__": isle(sys.argv[1],sys.argv[2])
