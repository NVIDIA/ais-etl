# SPDX-FileCopyrightText: Copyright (c) 2020-2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: MIT

REGISTRY_URL ?= docker.io/aistorage
RUNTIME_TAG_MODIFIER ?=

.PHONY: all
all:
	@REGISTRY_URL=$(REGISTRY_URL) RUNTIME_TAG_MODIFIER=$(RUNTIME_TAG_MODIFIER) bash builder.sh
