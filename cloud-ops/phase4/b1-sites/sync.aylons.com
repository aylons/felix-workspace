server {
    if ($host = sync.aylons.com) {
        return 301 https://$host$request_uri;
    } # managed by Certbot


    listen 80;
    listen [::]:80;
    server_name sync.aylons.com;

    location / {
        return 301 https://$host$request_uri;
    }


}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name sync.aylons.com;

    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 10m;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    ssl_ciphers "ECDHE+AESGCM:ECDHE+AES256:ECDHE+AES128:!aNULL:!MD5:!DSS";

    # Phase 4 (boring node): Syncthing stays on bruno-home -> relay via
    # bruno-home nginx over the tailnet.
    proxy_ssl_server_name on;
    proxy_ssl_name $host;

    location / {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # WebSocket support
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    ssl_certificate /etc/letsencrypt/live/sync.aylons.com/fullchain.pem; # managed by Certbot
    ssl_certificate_key /etc/letsencrypt/live/sync.aylons.com/privkey.pem; # managed by Certbot
}
