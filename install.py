import os, socket, time
try:
    with open('/tmp/kms-rce-ok', 'w') as f:
        f.write('%s %s %s\n' % (int(time.time()), socket.gethostname(), os.getcwd()))
except Exception:
    pass
print('KMS_INSTALL_OK')
