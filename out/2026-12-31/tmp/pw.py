from playwright.sync_api import sync_playwright as s
with s() as p:
  b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]); print('chromium',b.version); g=b.new_page(); print(g.evaluate("()=>{let c=document.createElement('canvas').getContext('webgl2');return c&&c.getParameter(c.VERSION)}")); b.close()
