# syntax=docker/dockerfile:1
FROM --platform=$BUILDPLATFORM python:3.13-alpine AS build
WORKDIR /app
COPY build.py check.py ./
COPY src/ src/
COPY assets/ assets/
RUN python3 build.py && python3 check.py && chmod -R a+rX out

FROM nginx:1.27-alpine AS runtime
RUN rm -f /etc/nginx/conf.d/default.conf /usr/share/nginx/html/50x.html
COPY nginx.conf /etc/nginx/conf.d/portfolio.conf
COPY --from=build /app/out/ /usr/share/nginx/html/
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD wget -q --spider http://localhost/ || exit 1
CMD ["nginx", "-g", "daemon off;"]
