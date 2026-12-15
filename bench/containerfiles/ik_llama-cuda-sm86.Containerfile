# ik_llama.cpp for deepthought's RTX 3060 (sm_86), built from a pinned main commit.
# Derived from the repo's docker/ik_llama-cuda.Containerfile, without BuildKit-only features (cache/bind mounts) so
# community.docker.docker_image can build it, and without the Python tools: one runtime image with all binaries
# (llama-bench, llama-server, llama-cli). Build context: a checkout of ik_llama.cpp incl. .git (for the build number).
ARG CUDA_VERSION=12.6.2
FROM docker.io/nvidia/cuda:${CUDA_VERSION}-devel-ubuntu24.04 AS build
RUN apt-get update && apt-get install -yq --no-install-recommends \
      ca-certificates build-essential libcurl4-openssl-dev cmake git && rm -rf /var/lib/apt/lists/*
COPY . /app
WORKDIR /app
RUN cmake -B build -DGGML_NATIVE=ON -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=86-real -DLLAMA_CURL=ON \
      -DCMAKE_EXE_LINKER_FLAGS="-Wl,--allow-shlib-undefined" && \
    cmake --build build --config Release -j"$(nproc)" && \
    mkdir -p /dist/lib /dist/bin && find build -name "*.so" -exec cp {} /dist/lib \; && cp build/bin/* /dist/bin/

FROM docker.io/nvidia/cuda:${CUDA_VERSION}-runtime-ubuntu24.04
RUN apt-get update && apt-get install -yq --no-install-recommends libgomp1 libcurl4 curl ca-certificates && \
    rm -rf /var/lib/apt/lists/*
ENV LD_LIBRARY_PATH=/app/lib
COPY --from=build /dist/lib /app/lib
COPY --from=build /dist/bin /app
WORKDIR /app
ENTRYPOINT ["/app/llama-server"]
