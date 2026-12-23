"""Compile the real screen and check on/unlock edges without hardware."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from helpers import TOP


@unittest.skipUnless(os.name == 'posix', 'native screen fixture')
class WifiWake(unittest.TestCase):
    def test_screen_soft_pin_unlock_idempotence_and_charger_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            code=r'''#define UI_HOST
#define UI_RUN "TEST_RUN"
#define main simulator_main
#include "u30pro_ui.c"
#undef main
int main(void) {
 ui_init_canvases(); g_ms=vclock=10000; last_act=g_ms;
 state_write(); for(int i=0;i<20;i++)state_write();
 puts("INITIAL_DONE");
 go_sleep(); wake(); wake(); for(int i=0;i<20;i++)state_write();
 puts("SCREEN_DONE");
 soft_unlock(); soft_unlock(); for(int i=0;i<20;i++)state_write();
 puts("SOFT_DONE");
 pin_store("1234"); lock_on=1; go_sleep(); wake();
 pin_open(PIN_UNLOCK); pin_press(1); pin_press(2); pin_press(3); pin_press(4);
 for(int i=0;i<20;i++)state_write();
 puts("PIN_DONE");
 charger_only=1; go_sleep(); wake(); soft_unlock(); state_write();
 puts("CHARGER_DONE"); return 0;
}'''.replace('TEST_RUN',tmp)
            (root/'test.c').write_text(code)
            binary=root/'test'
            subprocess.run(['cc','-std=gnu11','-O1','-Wall','-Wextra','-Werror',
                            '-fsanitize=undefined','-fno-sanitize-recover=all',
                            '-I',str(TOP/'devices/u30pro/native/tools'),str(root/'test.c'),
                            '-lm','-o',str(binary)],check=True)
            result=subprocess.run([str(binary)],capture_output=True,text=True,timeout=20)
            self.assertEqual(result.returncode,0,result.stderr)
            start=0
            for marker,expected in [('INITIAL_DONE',1),('SCREEN_DONE',1),('SOFT_DONE',1),('PIN_DONE',2),('CHARGER_DONE',0)]:
                end=result.stdout.index(marker,start)
                self.assertEqual(result.stdout[start:end].count('WIFI_WAKE\n'),expected,marker)
                start=end+len(marker)



    def test_key_actions_keep_the_first_sleep_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            code=r"""#define UI_HOST
#define UI_RUN "TEST_RUN"
#define access fixture_access
#define main simulator_main
#include "u30pro_ui.c"
#undef main
#undef access
static int wifi_sleep_record;
int fixture_access(const char *path,int mode) {
 (void)mode;
 return strcmp(path,"/run/unisoc-wifi-sleep/sleep.json")==0 && wifi_sleep_record ? 0 : -1;
}
int main(void) {
 ui_init_canvases();g_ms=vclock=10000;last_act=g_ms;pin_mode=0;locked=0;lock_on=0;
 key_long=KA_WIFI;key_double=KA_WIFI;key_power_double=KA_WIFI;
 wifi_sleep_record=1;ui_key_event(102,key_long_ms);
 puts("HOLD_DONE");
 wifi_sleep_record=0;vclock+=1000;ui_key_event(102,key_long_ms);
 puts("AWAKE_HOLD_DONE");
 wifi_sleep_record=1;vclock+=1000;ui_key_event(102,50);
 wifi_sleep_record=0;vclock+=100;ui_key_event(102,50);
 puts("DOUBLE_DONE");
 wifi_sleep_record=1;vclock+=1000;ui_key_event(116,50);
 wifi_sleep_record=0;vclock+=100;ui_key_event(116,50);
 puts("POWER_DOUBLE_DONE");
 charger_only=1;wifi_sleep_record=1;vclock+=1000;ui_key_event(102,key_long_ms);
 puts("CHARGE_DONE");return 0;
}""".replace('TEST_RUN',tmp)
            (root/'test.c').write_text(code)
            subprocess.run(['cc','-std=gnu11','-O1','-Wall','-Wextra','-Werror',
                '-fsanitize=undefined','-fno-sanitize-recover=all',
                '-I',str(TOP/'devices/u30pro/native/tools'),str(root/'test.c'),'-lm','-o',str(root/'test')],check=True)
            result=subprocess.run([str(root/'test')],capture_output=True,text=True,timeout=20)
            self.assertEqual(result.returncode,0,result.stderr)
            start=0
            for marker,command in [
                ('HOLD_DONE','key-long asleep'),('AWAKE_HOLD_DONE','key-long'),
                ('DOUBLE_DONE','key-double asleep'),('POWER_DOUBLE_DONE','key-power-double asleep')]:
                end=result.stdout.index(marker,start)
                commands=[line for line in result.stdout[start:end].splitlines() if line.startswith('RUN ')]
                self.assertEqual(commands,['RUN /usr/sbin/u30pro-panel-control '+command],marker)
                start=end+len(marker)
            self.assertNotIn('RUN ',result.stdout[start:])

if __name__=='__main__': unittest.main(verbosity=2)
