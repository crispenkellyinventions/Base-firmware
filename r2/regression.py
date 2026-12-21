import setup_after as new,setup_before as old
import json,sys,subprocess,time,shutil,hashlib
from http.client import HTTPConnection
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from unittest.mock import patch
from contextlib import contextmanager
@contextmanager
def server(a):
 class Handler(a.SetupHandler):
  def do_POST(self):
   self.server.origin=self.headers.get('Origin')
   super().do_POST()
 with a.ThreadingHTTPServer(('127.0.0.1',0),Handler) as s:
  s.host='127.0.0.1:'+str(s.server_port);s.route='/paired';s.queue=a.Queue(1);s.busy=False;s.lock=a.Lock();s.status='Ready'
  a.Thread(target=s.serve_forever,daemon=True).start()
  try:yield s
  finally:s.shutdown()
new.networks=lambda:(['Kitchen','Upstairs & beyond'],'Select')
fields=dict(name='Test Owner',email='test@example.org',pin='0412',network='Kitchen',ssid='',password='test-only')
for a in [old,new]:
 with server(a) as s:
  for origin,expected in [('http://wrong',403),('null',403),('http://'+s.host,303)]:
   c=HTTPConnection(s.host);c.request('POST',s.route,'install=1' if a==old else urlencode(fields),{'Origin':origin})
   r=c.getresponse();assert r.status==expected,r.status;r.read();c.close()
  assert s.queue.qsize()==1
  if a==new:
   item=s.queue.get()
   with patch.object(a,'run') as run,patch.object(a.subprocess,'run') as save:
    a.configure(item,print)
    assert 'Kitchen' in run.call_args.args
    doc=json.loads(save.call_args.kwargs['input'])
    assert doc['email']==fields['email'] and fields['password'] not in str(doc)
    p=doc['passcode']
    assert hashlib.pbkdf2_hmac('sha256',b'0412',bytes.fromhex(p['salt']),600000).hex()==p['hash']
   assert a.parse(urlencode(dict(fields,network='',password='')).encode())[3]==''
   assert a.parse(urlencode(dict(fields,ssid='Hidden')).encode())[5]
print('Form, profile hash, network selection and origin checks passed')
if '--chrome' not in sys.argv:sys.exit()
driver=subprocess.Popen(['chromedriver','--port=9515'])
def api(path,body=None):
 req=Request('http://127.0.0.1:9515/'+path,data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json'})
 return json.load(urlopen(req,timeout=25))['value']
try:
 time.sleep(2)
 session=api('session',{'capabilities':{'alwaysMatch':{'browserName':'chrome','goog:chromeOptions':{'args':['--headless','--window-size=412,900','--disable-dev-shm-usage']}}}})['sessionId']
 def call(action,body=None):return api('session/'+session+'/'+action,body)
 def js(script):return call('execute/sync',{'script':script,'args':[]})
 for a in (old,new):
  with server(a) as s:
   call('url',{'url':'http://'+s.host+s.route})
   if a==new:
    js('const f=document.forms[0]; for(const [k,v] of Object.entries('+json.dumps(fields)+')) f.elements.namedItem(k).value=v;')
   element=call('element',{'using':'css selector','value':'form button'})
   call('element/'+next(iter(element.values()))+'/click',{})
   time.sleep(0.6)
   body=js('return document.body.innerText')
   print(a.__name__,s.origin,body[:120])
   if a==new:assert s.busy and s.queue.qsize()==1 and 'Installing Tribox' in body and s.origin=='http://'+s.host
   else:assert '403' in body and not s.busy
finally:driver.terminate()
