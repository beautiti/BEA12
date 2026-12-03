# יומן רישום: סקריפטים ופלטי מכונה

## חקירה 1: אימות המחקר של הסוכן העיוור (הושלמה)

**מצב הקבצים:** כפי שהם ב־commit 5641b20. התוכן לא נערך. החבילה המיוצאת (`examiner_package`) מכילה עותק זהה לבית.

| קובץ | תפקיד | מספר שורות | sha256 |
|---|---|---|---|
| `scripts/c1_space.py` | סעיפים 01–06: מרחב, מסננים, ספירות על D, אופרטור המרווחים, E_supp, חסמים | 145 | `a8ae4cd99e9fb21bc6e72ebf3660015833e7df4d932001eb65c33170f57ff266` |
| `scripts/c2_sample.py` | סעיפים 07, 08, 10, 13: העברה, שוליים, מעברים, ספקטרום, מטריצות וערכים סינגולריים | 229 | `bdf4f1e7846a5dd2b9d960c6648554fbb835eec63f930597789a59c32c33d45f` |
| `scripts/c3_structure.py` | סעיפים 09, 11, 14, 15, 16: ביג'קציה, סימטריה ו־Aut, סריג ומוביוס, קשיחות, הפרעות | 210 | `ae3f882f6f164921132f343cd0bd34e371a0084f0ea3d1326394b97dd86d7668` |
| `scripts/c4_info.py` | סעיף 12: אורכי קוד | 24 | `7a991a6ece6f4a2af8bf0ddad27f909cbf7f0b09e8420e01f41fef97fc422530` |
| `scripts/c5_derived.py` | גדלים בנוסחה סגורה עבור ההוכחות | 34 | `9e4e4520bda9adfbabbe947f8715a515dbea2642078926de75502d8119c86329` |
| `scripts/c6_completion.py` | פריטי הסבב השני (F0–F9) | 208 | `45040ab8b74413bc60d8bd7ac0e56d9bd7faad9bf01fb13c52650dc8230c7cf9` |
| `scripts/c7_claims.py` | פסיקה לכל טענה בממצאים (F12) | 292 | `8d7a0b07b9a8f1f2e03288ee836837d1072fc75c8c52d3d5242afc040c7a18c2` |
| `scripts/check_coverage.py` | בודק כיסוי: לכל פריט ביומן יש ראיה בדוח | 72 | `9866de94e05087ced45d2b0a95cf3989512ca687aa54127bebcb0f7a18824ef9` |
| `scripts/check_report.py` | בודק נכונות: ערכים, ציטוטים, מספרים בלי מקור, אילוצי עקביות | 98 | `69215426ac81733919be32f90866f1d0d1ee23423795570a55edd208de3296a4` |
| `scripts/crosscheck.py` | מיזוג למקורות והשוואה צולבת מול T01–T19 | 87 | `36a50198c66363aeab0e47ae28b1b1fae243e1e2dceb485bdb49d0854bed0ff5` |
| `scripts/make_all.sh` | הרצת כל הצינור לפי הסדר | 55 | `c7e2dfa6185cc4aa201d66d1fe434a057db595b817462669972a94edeef7f690` |
| `scripts/render.py` | יצירת הדוח מקובץ המקורות | 607 | `6018b82958dd7a12cfa67239ca4cb8e59f2f3fb142d5399e528ae00e5dd30f46` |
| `scripts/stage0_core.py` | שלב 0 (פורמט התאריך, S11) ושכבת הליבה Δ | 199 | `a0ec60f8e9dfbefbe35768b7fa05fa1a5a07e7511108552e2398e0c0e9da8ee8` |
| `scripts/xcommon.py` | עזרים משותפים באריתמטיקה מדויקת, קריאת הקובץ, הגדרת S11 בלי מודל | 96 | `6e52cc62f316763812091d191673cf52d7133301acb66e7969e7673a8834c6de` |
| `results/S11_G_S_per_row.csv` | פלט מכונה גולמי | 1750 | `0be7a614446cbbca4f4c11e7f5b709b6b5f73f3c413db0448e90b4f743fcb870` |
| `results/c1.json` | פלט מכונה גולמי | 1179 | `7d1b2854e01ce6681b44579e5c59c2f30fa7119cce2569dc50924abb415f1194` |
| `results/c1_output.txt` | פלט מכונה גולמי | 133 | `b5d43ce9a0df64129ecc718f9265d3767caf7368dd2fa38fe964a05aea81476f` |
| `results/c2.json` | פלט מכונה גולמי | 2052 | `267b91a4161cb275499d8c61f7681d5c3223fdbf273a19a5643f9cb25702aabe` |
| `results/c2_output.txt` | פלט מכונה גולמי | 373 | `47ef8a8ee83cb056d0360614e9ea26882681438aef2c392d2c5af3b4f9d5926e` |
| `results/c3.json` | פלט מכונה גולמי | 530 | `5eed7459b34908b6b27bdb0556bba8ff62c77601f22a7acceb2632b6cf81b5f1` |
| `results/c3_output.txt` | פלט מכונה גולמי | 69 | `7ba9e27becc6a7f26f15a8c39b758544d5c57e57b9639fffba17f6bb5a3a4f4a` |
| `results/c4.json` | פלט מכונה גולמי | 108 | `0de54f825d20bde1ebc2a21898a73436eadc149ad7350c6da84d2b2c0bc5ea02` |
| `results/c4_output.txt` | פלט מכונה גולמי | 18 | `8383801aafdbaa0fe006661d9e5abca57b52151ce5ebe288f7b70673c8e895ac` |
| `results/c5.json` | פלט מכונה גולמי | 98 | `1140770ef6059de39639114571d8fe03da4285406e6455e94165bca8b69f73f2` |
| `results/c5_output.txt` | פלט מכונה גולמי | 12 | `65a917b0d1157c4eb18f7cdf4bb9e73bde3d60793e20920576f8d977a6909fd8` |
| `results/c6.json` | פלט מכונה גולמי | 1316 | `7e54158bdadbb33bad82780accede4b6f31f78deb18afea8a5723205014649c8` |
| `results/c6_output.txt` | פלט מכונה גולמי | 93 | `b83abc391e3c29271a5f6be3a42fabf7ab64beb70d6ae119212a17946f85b6ca` |
| `results/c7.json` | פלט מכונה גולמי | 2548 | `7c82fda94c4afebe8676570d9cc0fa989aa815b93baee3068f21db5573bf2999` |
| `results/c7_output.txt` | פלט מכונה גולמי | 18 | `947cf92f851a9503ca8a1358b91afe78ed502baaf7d26e3cae6a009e41177634` |
| `results/crosscheck.json` | פלט מכונה גולמי | 4 | `66d27f9deed3105f59767e95922089dde6f0279d35ab209ebce632201ae86957` |
| `results/cx.json` | פלט מכונה גולמי | 1 | `31cdf87f79f6c3ff6b53529f36c037593c3c49c9db5d5aa17b4613ca8ce9cc94` |
| `results/report_marked.md` | פלט מכונה גולמי | 958 | `69e91eb5a0a055fcb178a84244b131bdb5c4491b314dab8fa4e157e130625107` |
| `results/sources.json` | פלט מכונה גולמי | 8269 | `4dcd788c291aa3a01e8ef3b9730077e0b66bb374315ace88f2c143a439e0e5f8` |
| `results/stage0_core.json` | פלט מכונה גולמי | 194 | `a2def2f28b7d977e686bd49e7270a1bf907a428d8a4e5fe510e8d868922795e6` |
| `results/stage0_core_output.txt` | פלט מכונה גולמי | 81 | `4d3da6f13404ab0cfc65dda2b7f6582bec02d125f3f3ad224c31e8b5c0679ede` |
| `inputs/structural_breaks_REPORT.md` | קלט | 60 | `446e90d62e4aeba9110cdc3596e7abfc383936b92363bdd450f697dca6c41d8f` |
| `REPORT_corrected_research.md` | הדוח, שנוצר ב־render.py | 958 | `6e8694f1aa2f9745734af0f38d4f4104288a1753e25e7c4ec160aa9717f45ac9` |
| `CHECKLIST.md` | יומן הבדיקות. הטביעה היא של הגרסה ב־commit 5641b20, לפני שנוסף חלק ה | 269 | `4a2367f941755d15658a28ba414911e6f687cd0a1d0ed67a6ec24862a9e80fef` |
| `README.md` | הוראות הרצה ורשימת נתיבים | 52 | `4b91d870b0dfe270f48a80bdc0b97e3b2bae4c95408591bd1eb62c8bad7c6069` |

## חקירה 2: פונקציית המעבר והצעד הבא (הושלמה)

הבדיקות מפורטות ב־`CHECKLIST.md`, חלק ה (מודולים M0–M6).

| קובץ | תפקיד | מספר שורות | sha256 |
|---|---|---|---|
| `inv2/i2_lib.py` | ספריית האלגוריתמים | 304 | `d3ea88ea376444c0b4a1beefbd9bddc4f9abf22fd77b1502fec80e347f5043fd` |
| `inv2/i2_selftest.py` | אימות סינתטי, M0.3–M0.8 | 121 | `9e91c23b169f568d002652bae3dae285f44a9758dbf6eb4ab0de381b4cb40d29` |
| `inv2/i2_data.py` | חילוץ הנתונים, M0.1–M0.2 | 38 | `6c10daa4f55a64c4d5c49d4dfd0e61142268e8552e530ed3ab541db355206e55` |
| `inv2/i2_modules.py` | מודולים 1–5 והטבלה המאוחדת | 198 | `f169abf525a6d1c2cc11a7d29b0270f0f5a9cd3a2d76f3669f246e4c614b99e6` |
| `inv2/render2.py` | יצירת דוח חקירה 2 | 212 | `f75fa76f43d069f5caae04c26b690c0b37474b496368a7e0d50db77b3265b8d2` |
| `inv2/check2.py` | בודק נכונות וכיסוי לחקירה 2 | 80 | `060f3827d843130fa43ee0cd95cf8512c9a2c2a2f4a20117c077d1ce7fb559b8` |
| `inv2/mark.py` | סימון פריטים ביומן וחישוב הסיכום | 34 | `5fee6e03aee82d42950529116c02e68f30e687deea0324eaf60ecf7849c3a4f8` |
| `inv2/make_inv2.sh` | הרצת חקירה 2 לפי הסדר | 12 | `ffa111293f41bb02970c44e4f9f0fa5bab40253d52782ffb04e475f6fc739ab7` |
| `REPORT_investigation2.md` | דוח חקירה 2 | 301 | `e0ef0926fa6d84749995d9a983e58dc2791e3e8c6c14c5e983f8d189a93968c9` |
| `inv2/results/S_train.json` | פלט מכונה גולמי | 1 | `04401024dbacee6138a16cbde293fffbf2232758605610cef0de9cafacfd46b7` |
| `inv2/results/m0.json` | פלט מכונה גולמי | 33 | `4fe7c90ec03219623b1ad9814d6ceb5130ef8e86b4cbdf36a869eef00ae943bd` |
| `inv2/results/m0_output.txt` | פלט מכונה גולמי | 14 | `78e82fb9bb869bb7ec4d4f653aaf16dafe75c517a19954aa90261afe0c57e732` |
| `inv2/results/modules.json` | פלט מכונה גולמי | 1040 | `dc33c1704ee343ebc97c2b17e6e7eebb3367b700693c27fd671da90ea641a091` |
| `inv2/results/modules_output.txt` | פלט מכונה גולמי | 62 | `a8aa3005afddb01b6a1d09392c4863643a4c3997322e34f8c6a381e7e447ecce` |
| `inv2/results/report2_marked.md` | פלט מכונה גולמי | 301 | `348c79da0d910ec2cf64776bc832f6889f79812c456f0e746aaa35c02ebed5bd` |
| `inv2/results/selftest.json` | פלט מכונה גולמי | 93 | `7901209b1b315ee5ea8ca59c0ea9ae61f3f31348f31e1261fc287c822452b1c2` |
| `inv2/results/selftest_output.txt` | פלט מכונה גולמי | 28 | `4f67cac9974d24cf0a4eed27acab9e47daca6e6769aaa276fde1a820faef81d2` |
| `inv2/results/seq.json` | פלט מכונה גולמי | 1 | `64428087f628e0ac82425a2e66c379faa3f6727da1440a61b85d803273e13acf` |
| `inv2/results/sources2.json` | פלט מכונה גולמי | 1370 | `fb3249e5184af8f3e30215ab2e2ab180614d4c3180c4acd7f0e3244e7185020e` |

## ביקורת על חקירה 2 ותיקונים (הושלמה)

הבדיקות מפורטות ב־`CHECKLIST.md`, חלק ו.

| קובץ | תפקיד | מספר שורות | sha256 |
|---|---|---|---|
| `inv2/review/r_fixes.py` | חישובי התיקונים, R1.1–R3.2 | 170 | `14f8643b900b6a0fab24496cbc1ab43de1c033e8f3b2d0bc683b924fe4e91a22` |
| `inv2/review/render_review.py` | יצירת דוח הביקורת | 157 | `9a801cb6f5d3ded524e260f9999fc841b9c17d10b38467242cc303015312acb2` |
| `inv2/review/check_review.py` | בודק נכונות וכיסוי לדוח הביקורת | 72 | `c0ad82a3b4885a6d013be4c26b62186a82af49326cf34bd44c8b841f31c06dd5` |
| `inv2/review/make_review.sh` | הרצת הביקורת לפי הסדר | 8 | `a0c44f8399febb0794c12b65b561e8bcc58f0e26b5ea893808a7c9a167bed401` |
| `REPORT_investigation2_review.md` | דוח הביקורת על חקירה 2 | 118 | `99cc39542ec76b7476fb383079a5532c72ea3bb2c31bb9ebc924f873f9eb9341` |
| `inv2/review/results/fixes.json` | פלט מכונה גולמי | 167 | `2de4e06c4cb2e4130aabcfb90d4161a4f1e5d544bfd9a573355c413aab7504e2` |
| `inv2/review/results/fixes_output.txt` | פלט מכונה גולמי | 54 | `1ea2d236cbe031650d583235edcc58df11587d38303fa0a079090e92dbc6237a` |
| `inv2/review/results/review_marked.md` | פלט מכונה גולמי | 118 | `0944ffe5c88895d927c320151e46e0de32966ec28a03b6b75085b6cb18c2653c` |
| `inv2/review/results/sources_review.json` | פלט מכונה גולמי | 1496 | `62db3c24a76a36a66f42e156a041f1c8c07311b8e5965fb41e98a3729c9d6444` |
