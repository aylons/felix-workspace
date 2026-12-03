upstream homeassistant {
    server 100.90.175.98:8123;
}

server {
    listen 80;
    listen [::]:80;
    server_name home.aylons.com;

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
    server_name home.aylons.com;

    ssl_certificate /etc/letsencrypt/live/home.aylons.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/home.aylons.com/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;

    proxy_buffering off;

    # Phase 4 (boring node): /ebay-webhook, /mpc/, /scout/* backends still live
    # on bruno-home (loopback ports there) -> relay via bruno-home nginx over
    # the tailnet, preserving the original paths; bruno-home applies its own
    # location rewrites exactly as before.
    proxy_ssl_server_name on;
    proxy_ssl_name $host;

    location /ebay-webhook {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /alexa {
        root /var/www/html;
        try_files /alexa.html =404;
    }

    location /mpc/ {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_buffering off;
    }

    location /mpc {
        return 301 /mpc/;
    }

    location /scout/api/ {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /scout/ {
        proxy_pass https://100.78.234.86;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location = /scout {
        return 301 /scout/;
    }

    location / {
        proxy_pass http://homeassistant;
        proxy_set_header Host $host;
        proxy_redirect http:// https://;
        proxy_http_version 1.1;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
