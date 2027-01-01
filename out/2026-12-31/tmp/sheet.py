from PIL import Image
s=Image.new('RGB',(2160,2700))
for i in range(9):
  s.paste(Image.open(f'out/2026-12-31/render/slide-0{i+1}.png').convert('RGB').resize((720,900)),(i%3*720,i//3*900))
s.save('out/2026-12-31/tmp/sheet.jpg')
