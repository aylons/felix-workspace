server {
    listen 80;
    server_name jupyter.aylons.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name jupyter.aylons.com;

    ssl_certificate /etc/letsencrypt/live/jupyter.aylons.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/jupyter.aylons.com/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;

    # Phase 4 (boring node): Jupyter stays on bruno-home -> relay via
    # bruno-home nginx over the tailnet.
    proxy_ssl_server_name on;
    proxy_ssl_name $host;

    location / {
        proxy_pass https://100.78.234.86;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location ~* /api/kernels/.* {
        proxy_pass https://100.78.234.86;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        # WebSocket support
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_read_timeout 86400;
    }
}
