# Verify the status statements against the files
# timestamp: 2026-11-14T11:43:49.028Z
cd /home/user/Mor/investigation7 && ps aux | grep "run.py" | grep -v grep | wc -l; tail -3 outputs_subset150_log.txt; date +%H:%M; ls outputs/S11_subset150 | grep -c automata; ls outputs/S11_subset150 | grep -c mealy; unzip -l ../investigation7_interim.zip | grep -c "outputs/S11_subset150/.*json"; unzip -l ../investigation7_interim.zip | grep -c "2_automata"; python3 -c "
import json;r=json.load(open('outputs/S11_subset150/0.1.json'));print(r['result']['first_last_date'])"; grep -c "resumed" outputs_subset150_log.txt; python3 -I -c "
import sys;sys.path.insert(0,'.');import s_lib,glob,json
fs=glob.glob('outputs/S11_subset150/*.json');print(len(fs), all(json.load(open(f))['spec_sha256']==s_lib.SIG for f in fs))"
