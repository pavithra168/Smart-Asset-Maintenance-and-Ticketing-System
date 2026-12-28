#!/usr/bin/env bash
# One-time setup on a fresh Ubuntu 24.04 server. Run from the repo root:
#   sudo bash deploy/setup.sh
set -euo pipefail
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y apache2 libapache2-mod-php php-mysql \
    mariadb-server python3-pandas python3-sklearn
service mariadb start

mkdir -p /var/www/asset
cp -r ASSETMANGPRJ/. /var/www/asset/

DB_PASS=$(openssl rand -hex 16)
mysql -e "CREATE DATABASE asset_mang;
CREATE USER 'asset'@'localhost' IDENTIFIED BY '$DB_PASS';
GRANT SELECT, INSERT, UPDATE, DELETE ON asset_mang.* TO 'asset'@'localhost';"
mysql asset_mang < ASSETMANGPRJ/asset_mang.sql

# Replace the public demo passwords with random ones
for email in admin@example.com pmo@example.com tech@example.com; do
    PW=$(openssl rand -hex 6)
    HASH=$(php -r 'echo password_hash($argv[1], PASSWORD_DEFAULT);' "$PW")
    mysql asset_mang -e "UPDATE users SET password='$HASH' WHERE email='$email';"
    echo "LOGIN  $email  $PW"
done

cat > /etc/apache2/sites-available/asset.conf <<CONF
<VirtualHost *:80>
    DocumentRoot /var/www/asset
    SetEnv DB_USER asset
    SetEnv DB_PASS $DB_PASS
    <Directory /var/www/asset>
        Options -Indexes
        Require all granted
        <FilesMatch "\.(sql|csv|py)$">
            Require all denied
        </FilesMatch>
    </Directory>
</VirtualHost>
CONF
chmod 600 /etc/apache2/sites-available/asset.conf
a2dissite 000-default
a2ensite asset
service apache2 restart
echo "Done. Save the LOGIN lines above."
