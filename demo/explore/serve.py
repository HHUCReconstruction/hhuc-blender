"""Local-only viewer and single-job Cycles bridge. No network services required."""
import argparse
import http.server
import json
import math
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.request
import webbrowser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WEB = ROOT / "build/library-web"
JOBS = ROOT / "build/library-stills"
BASE = ROOT / "build/HHUC.blend"
TYPES = {"index.html":"text/html", "viewer.css":"text/css",
         **{x: "text/javascript" for x in ("three.min.js","images.js","geometry.js","viewer.js","lighting.js")}}
TOKEN = secrets.token_urlsafe(25)
lock = threading.Lock()
jobs = {}


def bounded(value, a, b):
    if type(value) not in (float,int) or not math.isfinite(value) or not a <= value <= b:
        raise ValueError("Camera value out of range")
    return value


def camera(data):
    eye = [bounded(x,a,b) for x,(a,b) in zip(data["eye"],[(-80,100),(34,160),(.1,110)],strict=True)]
    d = [bounded(x,-1,1) for x in data["direction"]]
    if len(d)!=3 or not .99 < sum(x*x for x in d) < 1.01 or abs(d[2])>.99999:
        raise ValueError("Bad direction")
    aspect=bounded(data["aspect"],.22,5)
    edge=1920
    return dict(eye=eye,direction=d,fov=bounded(data["fov"],25,85),time=bounded(data["time"],6,22),
                clouds=bounded(data["clouds"],0,1),warm=bounded(data["warm"],0,1),
                exposure=bounded(data["exposure"],-1.5,2.5),trees=bool(data["trees"]),
                width=round(edge*min(aspect,1)),height=round(edge/max(1,aspect)))


def render(key,p):
    job=jobs[key]
    try:
        folder=job["folder"]
        (folder/"camera.json").write_text(json.dumps(p,ensure_ascii=False),"utf8")
        cmd=[str(args.blender),"--factory-startup","-b",str(BASE),"-t","10","--python-exit-code","80",
             "-P",str(HERE/"cycles.py"),"--",str(folder)]
        with (folder/"blender.log").open("wb") as out:
            result=subprocess.run(cmd,env=dict(os.environ,TEMP=str(folder),TMP=str(folder),PYTHONUTF8="1"),
                   cwd=ROOT,stdout=out,stderr=subprocess.STDOUT,timeout=1500,
                   creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        if result.returncode or not (folder/"view.jpg").is_file():
            raise RuntimeError("Blender render failed")
        job["state"]="ready"
    except Exception as error:
        job["state"]="error"
        job["error"]=str(error)


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args): pass

    def send(self,status,content,typ="application/json"):
        raw=content if isinstance(content,bytes) else json.dumps(content).encode()
        self.send_response(status)
        self.send_header("Content-Type",typ+("; charset=utf-8" if typ!="image/jpeg" else ""))
        self.send_header("Content-Length",str(len(raw)))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Cross-Origin-Resource-Policy","same-origin")
        self.send_header("X-Frame-Options","DENY")
        self.end_headers()
        try:self.wfile.write(raw)
        except (BrokenPipeError,ConnectionResetError,ConnectionAbortedError):pass

    def do_GET(self):
        if self.headers.get("Host")!=host:return self.send(403,{})
        path=self.path.split("?",1)[0]
        if path=="/session":return self.send(200,{"token":TOKEN,"name":"HHUC library"})
        if path.startswith("/job/"):
            if self.headers.get("X-Viewer")!=TOKEN:return self.send(403,{})
            job=jobs.get(path[5:])
            if not job:return self.send(404,{})
            stage=job["state"]
            log=job["folder"]/"blender.log"
            if stage=="loading" and log.exists() and b"CYCLES CAMERA READY" in log.read_bytes():
                stage="rendering"
            return self.send(200,{"state":stage})
        if path.startswith("/still/"):
            job=jobs.get(path[7:])
            if job and job["state"]=="ready":
                return self.send(200,(job["folder"]/"view.jpg").read_bytes(),"image/jpeg")
        name="index.html" if path=="/" else path[1:]
        if name in TYPES and (WEB/name).is_file():return self.send(200,(WEB/name).read_bytes(),TYPES[name])
        return self.send(404,{})

    def do_POST(self):
        if (self.path!="/render" or self.headers.get("Host")!=host or self.headers.get("Origin")!=url
            or self.headers.get("X-Viewer")!=TOKEN):
            return self.send(403,{})
        try:
            length=int(self.headers.get("Content-Length","0"))
            if not 1<=length<=2048:raise ValueError()
            p=camera(json.loads(self.rfile.read(length)))
        except (ValueError,KeyError,TypeError,OverflowError):
            return self.send(400,{"error":"invalid camera"})
        with lock:
            if any(j["state"]=="loading" for j in jobs.values()):return self.send(409,{"error":"busy"})
            if shutil.disk_usage(JOBS).free < 1024**3:return self.send(507,{})
            key=secrets.token_hex(12)
            folder=JOBS/key
            folder.mkdir()
            jobs[key]=dict(folder=folder,state="loading")
            threading.Thread(target=render,args=(key,p),daemon=True).start()
        return self.send(202,{"key":key})


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--port",type=int,default=18763)
    parser.add_argument("--blender",type=Path,default=Path(r"D:\Blender\blender.exe"))
    parser.add_argument("--open",action="store_true")
    args=parser.parse_args()
    host=f"127.0.0.1:{args.port}"
    url="http://"+host
    JOBS.mkdir(exist_ok=True,parents=True)
    if not args.blender.is_file() or not BASE.is_file():
        raise SystemExit("Blender or build/HHUC.blend missing")
    try:server=http.server.ThreadingHTTPServer(("127.0.0.1",args.port),Handler)
    except OSError:
        if args.open:
            with urllib.request.urlopen(url+"/session",timeout=2) as f:
                if json.load(f).get("name")=="HHUC library":
                    webbrowser.open(url)
                    raise SystemExit(0)
        raise
    print(url,flush=True)
    if args.open:webbrowser.open(url)
    server.serve_forever()
