import json,time,subprocess
g=subprocess.Popen(["sleep","300"])   # a grandchild that must die too
print(json.dumps({"type":"init","grandchild":g.pid}),flush=True)
for i in range(10000):
    print(json.dumps({"type":"delta","n":i}),flush=True); time.sleep(0.02)
