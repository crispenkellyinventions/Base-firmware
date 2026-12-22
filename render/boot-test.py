import setup as s
import pathlib,subprocess,sys,json,time
assert s.installed()
def fail(*a): raise AssertionError('Retry attempted another firmware download')
s.fetch=fail
def progress(msg):print(msg,flush=True)
try:
    import threading
    def monitor():
        time.sleep(11)
        subprocess.run(['journalctl','-b','-n','65','--no-pager'])
    threading.Thread(target=monitor,daemon=True).start()
    s.provision(progress,('Test','test@example.org','1234','','',False))
    assert json.loads(pathlib.Path('/var/lib/tribox-tv/.local/share/tribox-tv/owner.json').read_text())['name']=='Test'
    for service in ['NetworkManager.service','tribox-update.timer','tribox-tv.service','tribox-keep-awake.service']:
        assert s.run('systemctl','is-active',service)=='active'
    assert (s.STATE/'complete').exists()
    print('Setup completed with visible home')
    s.run('systemctl','restart','tribox-tv.service')
    s.run('/usr/lib/tribox-tv/wait-home',timeout=85)
    assert pathlib.Path('/run/tribox-tv/visible').exists()
    (s.STATE/'resume-tested').touch()
    time.sleep(16)
    assert s.run('systemctl','is-active','tribox-tv.service')=='active'
    assert s.run('systemctl','is-active','tribox-keep-awake.service')=='active'
    print("PASS: setup completed, Home visible twice, TV and keep-awake active")
    (s.STATE/'stable').touch()
finally:
    import traceback
    if sys.exc_info()[0]:traceback.print_exc()
    subprocess.run(['journalctl','-b','-u','tribox-tv.service','-n','55','--no-pager'])
