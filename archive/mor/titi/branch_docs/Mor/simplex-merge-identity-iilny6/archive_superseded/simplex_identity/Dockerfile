# Reproducible environment for simplex_identity (exact versions of the recorded run; see ENVIRONMENT.lock).
# Build (from the repository root):
#   docker build -f simplex_identity/Dockerfile -t simplex-identity simplex_identity
# Run the whole pipeline on a copy of the repository mounted at /work:
#   docker run --rm -v "$PWD":/work simplex-identity
# docker_ca/ may hold extra CA certificates needed only behind a TLS-intercepting proxy at build time; it is empty in the repository.
FROM ubuntu:24.04@sha256:9c7f200c07e3d4a03e7249d2c16bf66a51120fb876aa2242cf31451412543289
ARG HTTPS_PROXY
ARG HTTP_PROXY
ARG NO_PROXY
ENV DEBIAN_FRONTEND=noninteractive
COPY docker_ca/ /usr/local/share/ca-certificates/extra/
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && update-ca-certificates \
 && apt-get install -y --no-install-recommends python3 python3-venv make \
      libgmp-dev=2:6.3.0+dfsg-2ubuntu6.1 libcdd-dev=094m-1.1build1 lrslib=0.71b-2.1build2 normaliz=3.10.2+ds-1build1 \
      build-essential python3-dev \
 && rm -rf /var/lib/apt/lists/*
RUN python3 -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir \
      numpy==2.5.3 scipy==1.18.1 openpyxl==3.1.5 pycddlib==3.0.2 pytest
ENV PATH=/opt/venv/bin:$PATH
WORKDIR /work
CMD ["bash", "-o", "pipefail", "-c", "make -f simplex_identity/Makefile all && python3 -I simplex_identity/time_layer_v2/time_layer_v2.py > simplex_identity/time_layer_v2/report.txt && tail -3 simplex_identity/time_layer_v2/report.txt"]
