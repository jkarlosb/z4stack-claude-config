# Lista (solo rutas y modo) ficheros con pinta de secreto que puede leer el usuario actual.
find / -xdev \( -path /proc -o -path /sys -o -path /usr -o -path /lib -o -path /snap -o -path /var/lib/dpkg -o -path /etc/ssl/certs \) -prune -o -type f -readable \
  \( -name '.env' -o -name '*.env' -o -name 'config.php' -o -name 'wp-config.php' -o -name 'rclone.conf' -o -name '*.pem' -o -name '*.key' \
     -o -name 'id_rsa*' -o -name 'id_ed25519*' -o -name '*_ed25519' -o -name '*.sql' -o -name '*.sql.gz' -o -name '.git-credentials' -o -name 'credentials*' \
     -o -name '*.json' -path '*cred*' -o -name '.my.cnf' -o -name 'secrets*' -o -name '*.p12' \) ! -name '*.pub' -printf '%m %u:%g %p\n' 2>/dev/null | sort -k3 | head -200
