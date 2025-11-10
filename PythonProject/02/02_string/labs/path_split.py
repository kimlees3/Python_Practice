
# /etc/security/pam_security.so
# -> path: /etc/security
# -> file: pam_secuSSty.so

PATH = input('Path: ')
print(f"path: {'/'.join(PATH.split('/')[0:-1])}")
print(f"file: {PATH.split('/')[-1]}")


