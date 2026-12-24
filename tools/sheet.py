import sys
from PIL import Image
out=sys.argv[1]; cols=int(sys.argv[2]); files=sys.argv[3:]
ims=[Image.open(f).convert('RGB').resize((352,242)) for f in files]
rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(352*cols,242*rows))
for n,i in enumerate(ims): s.paste(i,((n%cols)*352,(n//cols)*242))
s.save(out)
