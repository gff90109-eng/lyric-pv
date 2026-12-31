import sys
from PIL import Image
# sheet.py out cols width files...
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
ims=[Image.open(f).convert('RGB') for f in fs]; h=round(w*ims[0].size[1]/ims[0].size[0]); r=-(-len(ims)//cols)
o=Image.new('RGB',(w*cols,h*r))
for i,x in enumerate(ims): o.paste(x.resize((w,h),Image.LANCZOS),(w*(i%cols),h*(i//cols)))
o.save(out,quality=93); print(o.size)
