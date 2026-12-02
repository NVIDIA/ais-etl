# SPDX-FileCopyrightText: Copyright (c) 2023-2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: MIT

TAG ?= latest
REGISTRY_URL ?= docker.io/aistorage
IMAGE_NAME ?= transformer_keras_preprocess

.PHONY: build push all

build:
	docker build -t $(REGISTRY_URL)/$(IMAGE_NAME):$(TAG) .

push: build
	docker push $(REGISTRY_URL)/$(IMAGE_NAME):$(TAG)

all: build push