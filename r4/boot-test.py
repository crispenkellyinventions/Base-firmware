import setup as s
import pathlib,subprocess,sys,json
assert s.installed()
assert s.firmware_installed()
def fail(*a): raise AssertionError('Retry attempted another firmware download')
s.fetch=fail
def progress(msg):
    print(msg)
    if msg.startswith('Opening your home'):
        assert json.loads(pathlib.Path('/var/lib/tribox-tv/.local/share/tribox-tv/owner.json').read_text())['name']=='Test'
        for service in ['NetworkManager.service','tribox-update.timer']:
            assert s.run('systemctl','is-active',service)=='active'
        (s.STATE/'resume-tested').touch()
        print('Resumed without download, profile saved, both services active')
        sys.exit(0)
s.provision(progress,('Test','test@example.org','1234','','',False))
