# Production Ready Nginx Container for Kanban Task Board
FROM nginx:1.25-alpine

LABEL maintainer="DevOps Team <devops@example.com>" \
      description="Production container for HTML5 Kanban Task Board Application" \
      version="1.0.0"

# Remove default nginx static files
RUN rm -rf /usr/share/nginx/html/* /etc/nginx/conf.d/default.conf

# Copy custom Nginx configuration
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf

# Copy frontend static application assets
COPY app/ /usr/share/nginx/html/

# Expose HTTP Port
EXPOSE 80

# Health check instruction
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost/healthz || exit 1

# Start Nginx in foreground
CMD ["nginx", "-g", "daemon off;"]
