import re
p = 'android/app/src/main/AndroidManifest.xml'
t = open(p, encoding='utf-8').read()
t = re.sub(r'android:label="[^"]*"', 'android:label="LPA"', t)
if 'android.permission.INTERNET' not in t:
    intent = '<intent><action android:name="android.intent.action.VIEW"/><data android:scheme="tel"/></intent>'
    if '<queries>' in t:
        t = t.replace('<queries>', '<queries>' + intent, 1)
    else:
        t = t.replace('</manifest>', '<queries>' + intent + '</queries></manifest>')
    t = t.replace('<application', '<uses-permission android:name="android.permission.INTERNET"/><application', 1)
open(p, 'w', encoding='utf-8').write(t)
print('manifest patched')
