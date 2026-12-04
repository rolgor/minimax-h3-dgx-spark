ARG LEGACY_IMAGE
FROM ${LEGACY_IMAGE} AS core
ARG COMFYUI_COMMIT=4ff9e8438fef74e5953a852e9ce22b738f0c837a
ARG FLAVOR
USER root
LABEL org.opencontainers.image.source="https://github.com/Comfy-Org/ComfyUI" \
      org.opencontainers.image.revision="${COMFYUI_COMMIT}" \
      org.opencontainers.image.version="0.47.0"
RUN set -eux; apt_marker=/tmp/comfyui-release.tar.gz; \
    curl -fsSL --retry 4 -o "$apt_marker" "https://codeload.github.com/Comfy-Org/ComfyUI/tar.gz/${COMFYUI_COMMIT}"; \
    mkdir /tmp/comfyui-release; tar -xzf "$apt_marker" --strip-components=1 -C /tmp/comfyui-release; \
    cp -a /opt/ComfyUI/custom_nodes/. /tmp/comfyui-release/custom_nodes/; \
    rm -rf /opt/ComfyUI "$apt_marker"; mv /tmp/comfyui-release /opt/ComfyUI
WORKDIR /opt/ComfyUI
RUN unset PIP_CONSTRAINT; python -m pip list --format=freeze | grep -Ei '^(torch|torchvision|torchaudio|triton|numpy)==' >/tmp/vendor-constraints.txt \
    && sed -E '/^(torch|torchvision|torchaudio)$/d' requirements.txt >/tmp/core-requirements.txt \
    && python -m pip install --no-cache-dir -c /tmp/vendor-constraints.txt -r /tmp/core-requirements.txt av==17.1.0 comfy-angle==0.1.1 \
    && test "$(python -c 'from comfyui_version import __version__; print(__version__)')" = 0.47.0
RUN unset PIP_CONSTRAINT; if [ "$FLAVOR" = render ]; then \
      python -m pip uninstall -y opencv-python opencv-python-headless && \
      python -m pip install --no-cache-dir -c /tmp/vendor-constraints.txt opencv-python-headless==5.0.0.93 && \
      python -c 'import cv2; assert cv2.getBuildInformation(); print(cv2.__version__)' && python -m pip check; \
    fi
FROM core AS render
COPY lan_access.py /opt/ComfyUI/lan_access.py
COPY install-access.py /tmp/install-access.py
COPY configure-rgthree.py /tmp/configure-rgthree.py
RUN python /tmp/install-access.py && python /tmp/configure-rgthree.py \
    && rm /tmp/install-access.py /tmp/configure-rgthree.py
WORKDIR /opt/ComfyUI
FROM core AS music
ARG TORCHAUDIO_COMMIT=87ff22e49ed0
RUN set -eux; unset PIP_CONSTRAINT; \
    curl -fsSL --retry 4 -o /tmp/audio.tar.gz "https://codeload.github.com/pytorch/audio/tar.gz/${TORCHAUDIO_COMMIT}"; \
    mkdir /tmp/audio; tar -xzf /tmp/audio.tar.gz --strip-components=1 -C /tmp/audio; \
    export PYTORCH_VERSION="$(python -c 'import torch; print(torch.__version__)')"; \
    MAX_JOBS=6 python -m pip install --no-cache-dir --no-build-isolation --no-deps --force-reinstall /tmp/audio; \
    sed -i '/^torchaudio==/Id' /tmp/vendor-constraints.txt; \
    python -m pip install --no-cache-dir -c /tmp/vendor-constraints.txt huggingface-hub==1.31.0 pynvml==13.0.1 nvidia-ml-py==13.580.82; \
    python -m pip check; \
    python -c 'import torch,torchaudio,demucs; x=torch.zeros(1,8000); assert torchaudio.functional.resample(x,8000,16000).shape[-1]==16000'; \
    /opt/seed-env/bin/python -c 'import torch,torchaudio,transformers; assert transformers.__version__=="4.46.3"'; \
    rm -rf /tmp/audio /tmp/audio.tar.gz
# The upstream audio tools pin permits ONNX and TensorBoard to share protobuf 4.25.
RUN unset PIP_CONSTRAINT; /opt/seed-env/bin/python -m pip install --no-cache-dir --no-deps \
      'descript-audiotools @ https://codeload.github.com/descriptinc/audiotools/tar.gz/ffe03e96b4d2dfb3ddecad289a6a95a7e96cc8c6' \
      protobuf==4.25.9 \
    && /opt/seed-env/bin/python -m pip check \
    && /opt/seed-env/bin/python -c 'import dac, onnx, tempfile; from torch.utils.tensorboard import SummaryWriter; tmp=tempfile.TemporaryDirectory(); writer=SummaryWriter(tmp.name); writer.add_scalar("compatibility", 1, 0); writer.close(); tmp.cleanup()'
WORKDIR /workspace
