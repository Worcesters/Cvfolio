# Build & watch Tailwind CSS for the AngularJS static frontend.
FROM node:22-alpine

WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci

COPY tailwind.config.js ./
COPY static/css/input.css ./static/css/input.css
COPY static/partials ./static/partials
COPY static/js ./static/js
COPY static/images ./static/images
COPY static/videos ./static/videos
COPY templates ./templates

# Compile CSS once at image build (production artifact).
RUN npm run build:css

COPY docker/angular/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
CMD ["watch"]
