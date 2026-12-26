"""Regression tests for file-only action/response diagnostics and Wi-Fi address checks."""
import importlib.util, json, os, subprocess, sys, tempfile, types, unittest
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
# The QR library is already present in the actual bootstrap; these tests don't render QR.
sys.modules.setdefault('qrcodegen',types.SimpleNamespace(QrCode=object))
spec=importlib.util.spec_from_file_location('setup',Path(__file__).with_name('setup_after.py'))
setup=importlib.util.module_from_spec(spec)
spec.loader.exec_module(setup)
class Diagnostics(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory()
  self.addCleanup(self.temp.cleanup)
  self.state=Path(self.temp.name)
  self.patch=patch.object(setup,'STATE',self.state);self.patch.start();self.addCleanup(self.patch.stop)
 def events(self):
  return [json.loads(line) for line in (self.state/'diagnostics.jsonl').read_text().splitlines()]
 def test_success_and_response(self):
  with redirect_stdout(StringIO()) as out,redirect_stderr(StringIO()) as err:
   result=setup.run(sys.executable,'-c','print("response")')
  self.assertEqual(result,'response')
  self.assertEqual(out.getvalue()+err.getvalue(),'')
  started,finished=self.events()
  self.assertEqual(started['action'],finished['action'])
  self.assertEqual(finished['returncode'],0)
  self.assertEqual(finished['stdout'],'response\n')
  self.assertEqual((self.state/'diagnostics.jsonl').stat().st_mode&0o777,0o600)
 def test_failure_and_response(self):
  with self.assertRaises(subprocess.CalledProcessError):
   setup.run(sys.executable,'-c','import sys;print("actual reason",file=sys.stderr);sys.exit(7)')
  end=self.events()[-1]
  self.assertEqual(end['event'],'command.exception')
  self.assertEqual(end['returncode'],7)
  self.assertIn('actual reason',end['stderr'])
 def test_timeout(self):
  with self.assertRaises(subprocess.TimeoutExpired):
   setup.run(sys.executable,'-c','import time;time.sleep(2)',timeout=.05)
  self.assertEqual(self.events()[-1]['error'],'TimeoutExpired')
 def test_credentials_not_recorded(self):
  with patch.object(setup.subprocess,'run',return_value=subprocess.CompletedProcess([],1,'SECRET-PASS','SECRET-PASS')):
   setup.exec_action(['nmcli','device','wifi','connect','SSID','password','SECRET-PASS'])
  self.assertNotIn('SECRET-PASS',(self.state/'diagnostics.jsonl').read_text())
 def test_saved_across_reopen(self):
  setup.trace('one');setup.trace('two')
  self.assertEqual([x['event'] for x in self.events()],['one','two'])
 def test_wireless_check_distinguishes_ethernet(self):
  network=[{'ifname':'eth0','addr_info':[{'scope':'global','local':'192.168.1.152'}]},
           {'ifname':'wlan0','addr_info':[]}]
  with patch.object(setup,'run',return_value=json.dumps(network)),patch.object(Path,'exists',return_value=True):
   self.assertIsNone(setup.address('wlan0'))
   self.assertEqual(setup.address(),'192.168.1.152')
 def test_wireless_address_detected(self):
  network=[{'ifname':'eth0','addr_info':[{'scope':'global','local':'192.168.1.152'}]},
           {'ifname':'wlan0','addr_info':[{'scope':'global','local':'192.168.1.180'}]}]
  with patch.object(setup,'run',return_value=json.dumps(network)),patch.object(Path,'exists',return_value=True):
   self.assertEqual(setup.address('wlan0'),'192.168.1.180')
 def run_provision(self,fail=False):
  calls=[]
  def command(*args,**kwargs):
   calls.append(args)
   if fail and args==('/usr/lib/tribox-tv/wait-home',):raise subprocess.CalledProcessError(1,args)
   return 'active'
  def process(args,**kwargs):
   calls.append(tuple(args))
   return subprocess.CompletedProcess(args,0,'','')
  # Only fake the external systemd/host state; run the entire real provision function.
  with patch.object(setup,'installed',return_value=True),patch.object(setup,'PENDING',self.state/'pending'),patch.object(setup,'run',side_effect=command),patch.object(setup,'exec_action',side_effect=process),patch.object(setup,'activate'),patch.object(setup.os,'access',return_value=True),patch.object(setup.os,'sync'),patch.object(Path,'is_file',return_value=True):
   real_exists=Path.exists
   def host_exists(p):
    if str(p)=='/run/tribox-tv/visible':return not fail
    if str(p)=='/run/tribox-wpa.conf':return False
    return real_exists(p)
   with patch.object(Path,'exists',host_exists):
    if fail:
     with self.assertRaisesRegex(RuntimeError,'Home screen failed'):setup.provision(lambda _:None)
    else:setup.provision(lambda _:None)
  return calls
 def test_full_provision_checks_home_before_complete(self):
  calls=self.run_provision()
  self.assertIn(('/usr/lib/tribox-tv/wait-home',),calls)
  self.assertTrue((self.state/'complete').exists())
  self.assertEqual(self.events()[-1]['event'],'provision.complete')
 def test_home_failure_preserves_evidence_and_no_complete_marker(self):
  calls=self.run_provision(fail=True)
  self.assertFalse((self.state/'complete').exists())
  self.assertIn('home.failure',[x['event'] for x in self.events()])
  self.assertIn(('systemctl','stop','tribox-tv.service'),calls)
  snapshot=[i for i,c in enumerate(calls) if c[0]=='journalctl']
  stop=calls.index(('systemctl','stop','tribox-tv.service'))
  self.assertTrue(snapshot and max(snapshot)<stop)
if __name__=='__main__':unittest.main()
