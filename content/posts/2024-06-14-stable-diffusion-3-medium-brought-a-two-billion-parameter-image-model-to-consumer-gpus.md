---
slug: "stable-diffusion-3-medium-brought-a-two-billion-parameter-image-model-to-consumer-gpus"
title: "Stable Diffusion 3 Medium brought a two-billion-parameter image model to consumer GPUs"
date: "2024-06-14T10:24:00+08:00"
categories: [technology]
description: "Stability AI released Stable Diffusion 3 Medium on 12 June, a 2-billion-parameter multimodal diffusion transformer with three text encoders, a 16-channel VAE and a community licence that allows small commercial use."
---

Text-to-image models have usually arrived as large API services before smaller open weights reached local machines, and the gap between the two shapes the choices available to developers. On 12 June, Stability AI released Stable Diffusion 3 Medium, a two-billion-parameter model designed to run on consumer graphics cards. The release sits below the larger SD3 Large and Ultra models and uses a multimodal diffusion transformer architecture rather than the earlier U-Net design.

The model has two billion parameters and uses three fixed pretrained text encoders, OpenCLIP-ViT/G, CLIP-ViT/L and T5-XXL, alongside a 16-channel variational autoencoder. It was pretrained on one billion images, then fine-tuned on 30 million high-quality aesthetic images and three million preference images. Stability said the smaller footprint lowered VRAM requirements enough for standard consumer GPUs, and the company collaborated with NVIDIA on a TensorRT-optimised version that it said delivered a 50 per cent performance increase.

The architecture is the main technical change. A multimodal diffusion transformer processes text and image tokens through shared transformer blocks, so the text encoders and the visual denoiser learn a joint representation instead of a separate conditioning path. The 16-channel VAE compresses images into a compact latent space, which reduces the memory and compute needed at each denoising step. The design also targets typography, where earlier diffusion models produced garbled letterforms, by giving the transformer stronger text conditioning.

Weights carry the Stability Community Licence. Research and non-commercial use are free, and commercial use is allowed for organisations and individuals with annual revenue below one million dollars, while larger enterprises need a separate licence. The split keeps the model open to small teams and artists while reserving large-scale commercial terms for negotiation, and it differs from a standard open-source licence because the revenue threshold is written into the grant. The model is also available through Stability's API and the Stable Assistant and Stable Artisan services.

Quality and typography claims come from Stability's own examples and benchmarking, and independent tests on diverse prompts and local hardware were still limited at release. The licence restricts the largest commercial users, and the model card notes that generated images can still contain anatomical errors or biased content. Running the model locally also requires a compatible GPU and the updated diffusers library, so the consumer-friendly claim depends on the hardware and software stack. The release did not include the larger SD3 Large weights.

Community benchmarks and third-party deployments will show how SD3 Medium compares with SD3 Large and with rival open models on text rendering, hands and prompt adherence. The licence terms will be tested by small commercial users and by enterprises that need clarity on the revenue threshold. For local deployment, the TensorRT build and quantised versions will determine whether the model is practical on mid-range cards as well as high-end workstations.
