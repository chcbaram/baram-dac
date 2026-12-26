"""네 층 그림을 docs/images/layers.png 로. python3 route/poured.py <폴더> 다음에 python3 route/layers.py <폴더>"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
W=sys.argv[1]+'/'; O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../docs/images/layers.png'); F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Unicode.ttf',20)
im=Image.new('RGB',(1950,1230),(24,26,30)); d=ImageDraw.Draw(im)
for i,(l,t) in enumerate(((1,'L1 부품, 신호, 전원'),(15,'L2 GND (끊지 않음)'),(16,'L3 전원 영역 (나머지는 GND)'),(2,'L4 신호 일부, GND'))):
    x,y=10+(i%2)*970,6+(i//2)*612; d.text((x,y),t,font=F,fill=(230,230,230)); im.paste(Image.open(W+f'pour_{l}.png').resize((960,576),Image.LANCZOS),(x,y+30))
im.save(O,optimize=True)
