# -*- coding: utf-8 -*-
"""bsk helper for butian-report: cooperate-sync context, multi-tab evaluate, OSS upload.

Requires: bsk CLI in PATH (or adjust BSK), an active logged-in butian session.
Usage (python):
    import bt_bsk as B
    ctx, obs, state = B.sync_ctx('152722440')      # tab id from `bsk tab create`
    print(B.ev('location.href', ctx=ctx, tab_id='152722440'))
    res = B.upload_image(r'C:/path/1.png', ctx, tab_id='152722440')  # returns JSON text
"""
import subprocess, json, os, base64

BSK = r'C:\Users\s\.local\bin\bsk.exe'
ENV = dict(os.environ)
ENV['BSK_AUTO_START'] = '0'
SESSION = 'ntwp'   # change to your bsk session id


def run(args, timeout=180):
    r = subprocess.run([BSK] + args, capture_output=True, text=True,
                       encoding='utf-8', env=ENV, timeout=timeout)
    return (r.stdout or ''), (r.stderr or ''), r.returncode


def sync_ctx(tab_id=None):
    """cooperate sync -> (context_id, observation_id, state_dict)."""
    args = ['cooperate', 'sync', '--session', SESSION, '--json']
    if tab_id:
        args += ['--tab-id', str(tab_id)]
    out, err, rc = run(args)
    try:
        d = json.loads(out)
    except Exception:
        raise RuntimeError('sync failed: ' + out[:300] + ' | ' + err[:300])
    return d.get('context_id'), d.get('observation_id'), d


def ev(expr, ctx=None, tab_id=None, timeout=180):
    """Evaluate JS in a tab with cooperate context. Raises on non-zero rc."""
    args = ['evaluate', '--session', SESSION]
    if tab_id:
        args += ['--tab-id', str(tab_id)]
    if ctx:
        args += ['--context', ctx]
    args += ['--unverified', '--timeout', '120s', expr]
    out, err, rc = run(args, timeout)
    if rc != 0 and not out.strip():
        raise RuntimeError('bsk evaluate failed rc=%s: ' % rc + (err or '')[:400])
    return out.strip()


def upload_image(path, ctx, name=None, tab_id=None):
    """Upload image via butian page UEditor endpoint; returns raw JSON text
    {"state":"SUCCESS","url":"https:\\/\\/oss-...png",...} (parse with json.loads)."""
    name = name or os.path.basename(path)
    b64 = base64.b64encode(open(path, 'rb').read()).decode()
    ev("window.__zkb64='';", ctx=ctx, tab_id=tab_id)
    for i in range(0, len(b64), 15000):
        ev("window.__zkb64+='%s';" % b64[i:i + 15000], ctx=ctx, tab_id=tab_id)
    expr = ("(async()=>{"
            "const bin=atob(window.__zkb64);const arr=new Uint8Array(bin.length);"
            "for(let i=0;i<bin.length;i++)arr[i]=bin.charCodeAt(i);"
            "const fd=new FormData();fd.append('upfile',new File([arr],%s,{type:'image/png'}));"
            "const r=await fetch('/Home/Ueditor/index?action=uploadimage',{method:'POST',body:fd,credentials:'include'});"
            "const t=await r.text();return t;"
            "})()" % json.dumps(name, ensure_ascii=False))
    return ev(expr, ctx=ctx, tab_id=tab_id, timeout=180)
