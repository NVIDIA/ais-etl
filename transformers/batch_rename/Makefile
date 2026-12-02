# SPDX-FileCopyrightText: Copyright (c) 2024-2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: MIT

TAG ?= latest
REGISTRY_URL ?= docker.io/aistorage

all: build push

build:
	docker build --no-cache -t $(REGISTRY_URL)/transformer_batch_rename:$(TAG) .

push:
	docker push $(REGISTRY_URL)/transformer_batch_rename:$(TAG)
