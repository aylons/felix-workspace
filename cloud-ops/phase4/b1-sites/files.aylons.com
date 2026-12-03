server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name files.aylons.com;

    location /.well-known/acme-challenge/ {
        root /var/www/html;
    }

    location / {
        return 301 https://$host$request_uri;
    }
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name files.aylons.com;

    client_max_body_size 10G;

    ssl_certificate /etc/letsencrypt/live/files.aylons.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/files.aylons.com/privkey.pem;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 10m;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    ssl_ciphers "ECDHE+AESGCM:ECDHE+AES256:ECDHE+AES128:!aNULL:!MD5:!DSS";

    # Phase 4 (boring node): backend still on bruno-home -> relay via
    # bruno-home nginx over the tailnet, original Host preserved ($host),
    # so the /pod/ static feed and the :8001 app behave exactly as before.
    proxy_ssl_server_name on;
    proxy_ssl_name $host;

    # regis private podcast feed (unguessable path, static files on bruno-home)
    location ^~ /pod/ZYzHsVMG0JGWdCbzkSNn74WrLDj4hZpCazFARc5mBq8/ {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        add_header X-Robots-Tag "noindex, nofollow" always;
        add_header Cache-Control "no-cache" always;
    }

    location / {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
