import json,subprocess,threading,time,os,http.server,tempfile,sys
def slow_txt(l): return 'has terrain=%s suspension=%s interrupted-marker=%s'%('Build the terrain' in l,'Fix the suspension' in l,'interrupted' in l.lower())
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s): s.send_response(404); s.end_headers()
    do_HEAD=do_GET
    def do_POST(s):
        n=int(s.headers.get('content-length',0)); body=json.loads(s.rfile.read(n) or b'{}')
        if not body.get('stream'): s.send_response(404); s.end_headers(); return
        last=json.dumps(body['messages'])
        print("REQ last:",slow_txt(last),"tools:",len(body.get('tools',[])),[t['name'] for t in body.get('tools',[]) if 'hemo' in t.get('name','')],flush=True)
        s.send_response(200); s.send_header('content-type','text/event-stream'); s.end_headers()
        def ev(t,d): d['type']=t; s.wfile.write(f"event: {t}\ndata: {json.dumps(d)}\n\n".encode()); s.wfile.flush()
        try:
            ev('message_start',{'message':{'id':'msg_x','type':'message','role':'assistant','model':body['model'],'content':[],'stop_reason':None,'stop_sequence':None,'usage':{'input_tokens':1,'output_tokens':1}}})
            ev('content_block_start',{'index':0,'content_block':{'type':'text','text':''}})
            slow='Build the terrain' in last and 'Fix the suspension' not in last
            for i in range(200 if slow else 3):
                ev('content_block_delta',{'index':0,'delta':{'type':'text_delta','text':f'w{i} '}}); time.sleep(.1 if slow else .01)
            ev('content_block_stop',{'index':0}); ev('message_delta',{'delta':{'stop_reason':'end_turn','stop_sequence':None},'usage':{'output_tokens':5}}); ev('message_stop',{})
        except (BrokenPipeError,ConnectionResetError): print("REQ aborted by client",flush=True)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
home=tempfile.mkdtemp()
env={'PATH':os.environ['PATH'],'HOME':home,'ANTHROPIC_API_KEY':'sk-ant-fake','ANTHROPIC_BASE_URL':f'http://127.0.0.1:{srv.server_port}','CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC':'1'}
p=subprocess.Popen(['claude','-p','--input-format','stream-json','--output-format','stream-json','--verbose','--include-partial-messages','--model','claude-opus-5-6'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env,cwd=home,text=True)
def send(o): p.stdin.write(json.dumps(o)+'\n'); p.stdin.flush()
def user(t): send({'type':'user','message':{'role':'user','content':t},'parent_tool_use_id':None})
threading.Timer(50,p.kill).start()
user('Build the terrain'); t0=time.time(); d=0; t_int=None; done=0
for line in p.stdout:
    m=json.loads(line); k=m['type']; now=time.time()-t0
    if k=='stream_event' and m['event']['type']=='content_block_delta':
        d+=1
        if d==5 and t_int is None:
            t_int=time.time(); send({'type':'control_request','request_id':'r1','request':{'subtype':'interrupt'}}); print(f'{now:.2f}s interrupt sent after {d} deltas')
    elif k=='control_response': print(f'{now:.2f}s control_response +{(time.time()-t_int)*1000:.0f}ms',json.dumps(m)[:200])
    elif k=='result':
        print(f'{now:.2f}s result',m['subtype'],m.get('is_error'), 'cost',m.get('total_cost_usd'), f'+{(time.time()-t_int)*1000:.0f}ms'); done+=1
        if done==1: user('Stop the terrain. Fix the suspension.')
        else: break
    elif k=='system': print(f'{now:.2f}s system',m.get('subtype'),m.get('session_id','')[:8], m.get('capabilities'))
p.stdin.close(); p.terminate()
