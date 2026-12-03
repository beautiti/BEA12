# Create directory and verify Rata Die convention
# timestamp: 2026-11-14T06:49:46.465Z
mkdir -p /home/user/Mor/investigation6/results && cd /home/user/Mor/investigation3 && sed -n 1,40p i3_check.py | head -5; python3 -c "import datetime; print(datetime.date(1,1,1).toordinal(), datetime.date(2011,3,5).toordinal(), datetime.date(2011,3,5).weekday())"
