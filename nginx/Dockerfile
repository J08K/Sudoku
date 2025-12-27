# nginx/Dockerfile
FROM nginx:1.29.4-alpine

# Remove default conf (optional but avoids surprises)
RUN rm -f /etc/nginx/conf.d/default.conf

# Copy your top-level nginx.conf (contains events{} + http{} + server{})
COPY nginx.conf /etc/nginx/nginx.conf

# Replace stdout/stderr log symlinks with real files
RUN rm -f /var/log/nginx/access.log /var/log/nginx/error.log \
  && mkdir -p /var/log/nginx \
  && touch /var/log/nginx/access.log /var/log/nginx/error.log \
  && chmod 644 /var/log/nginx/access.log /var/log/nginx/error.log

EXPOSE 80

# Keep the container in the foreground
CMD ["nginx", "-g", "daemon off;"]
