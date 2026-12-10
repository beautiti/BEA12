# LOG — maps4 (סוכן limit)
קלט: `angel33/data/stage2_colex_formal.csv`, SHA-256 `fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e`.
אובייקטי המערכת נלקחים מהמאגר (ראה ACK.md). הסביבה: python3, numpy, scipy 1.18.1 (qhull מציע הצעות בלבד, וכל החלטה נבדקת במדויק בשברים, כמו ב-`investigation8_v4/code/03_P128.py`). pycddlib אינו ניתן להתקנה כאן (הבנייה נכשלה). לכן חרוטי הצעדים נבנים בשיטה מדויקת עצמאית: qhull מציע, ואימות מדויק נעשה בשברים. התוצאה מושווית למספרי המערכת ב-S11.

### p_build.py `python3 code/p_build.py S1`
- start 2026-12-02T08:45:44, 1.1 s, status **OK** (exit 0)
- `out/P/P_S1.json` sha256 `db2a4fe828a18c8e00b4484891f0565bcb8f93dfc6731b564662e573f7bdd320`

### cone_test.py `python3 code/cone_test.py S1`
- start 2026-12-02T08:47:22, 16.0 s, status **OK** (exit 0)
- `out/cones/cones_S1.json` sha256 `57902e2f61c63c1bc47ec38a79b14021687b78fcd9815f30b590825a9bf51730`

### faces_test.py `python3 code/faces_test.py S1`
- start 2026-12-02T08:49:02, 1.1 s, status **OK** (exit 0)
- `out/faces/faces_S1.json` sha256 `c2c109eecd8831970f20daf3fbc8597156464fffb94442d46c3ca55a75ce704b`

### j_test.py `python3 code/j_test.py S1`
- start 2026-12-02T08:49:26, 0.9 s, status **OK** (exit 0)
- `out/j/j_S1.json` sha256 `1ceef53779f7eb2514ba14d4dd04a3d474b6555edc5a62a184029181d94f7c93`

### u_misc.py `python3 code/u_misc.py S1`
- start 2026-12-02T08:49:58, 1.4 s, status **OK** (exit 0)
- `out/misc/misc_S1.json` sha256 `7dde4024675c9f7c77134c068e2a6e4510338ac78b8ab19d1871603a791a0bb1`

### p_build.py `python3 code/p_build.py all`
- start 2026-12-02T08:45:45, 797.6 s, status **OK** (exit 0)
- `out/P/P_S1.json` sha256 `db2a4fe828a18c8e00b4484891f0565bcb8f93dfc6731b564662e573f7bdd320`
- `out/P/P_S2.json` sha256 `f9f7d2c3617cec23396223d463bfbd200b49c105f150f289efb50435b8557615`
- `out/P/P_S3.json` sha256 `1b4a3d906b05facb6afc528cdcf9e6fdbc72051fd4408fa506d39cb637e6f802`
- `out/P/P_S4.json` sha256 `25f0c36248d7e0e3f289036320ed539e53901b966862e30dd1b550ce645bffa1`
- `out/P/P_S5.json` sha256 `17113509da80d32045ca57b0cbd4724759cd491e7f100b279d0c650ac585640b`
- `out/P/P_S6.json` sha256 `c7acf9d0e1ce72e3d4f82522c6e96a788b8e097dd915feab502f420dd7664068`
- `out/P/P_S7.json` sha256 `8e861ab6385757de8905871b9bcd618ace20295fed25926f66e7cf0cd42796ad`
- `out/P/P_S8.json` sha256 `503f9cf148417da6c2cc64301ff86460218fce4cfe3639c1206c3c9ed4fc4929`
- `out/P/P_S9.json` sha256 `09941cc9c0e6f0761dc6b14c94e596425121c0178aee13d199ffc56eee6a2e57`
- `out/P/P_S10.json` sha256 `acf7fca09aa5765a99ab6125c939af9d17756ba4213eeec6bc1db0c5c9d3f838`
- `out/P/P_S11.json` sha256 `4fe5bfbdba771ca4591f69ed002a8ad595354801c897d9adf18a3a79a461a8e4`
