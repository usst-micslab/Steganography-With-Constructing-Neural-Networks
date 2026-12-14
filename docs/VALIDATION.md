# Validation and implementation notes

The reference implementation is [Chenyiax/model_steganography](https://github.com/Chenyiax/model_steganography). The tests below used the authors' 128-bit encoder and decoder, Python 3.10.20, PyTorch 2.7.1+cu128, torchvision 0.22.1 and bchlib 2.1.3 on a Windows CUDA workstation.

## Image classifier

The standard `example_cv.py --model resnet --dataset fashionmnist --epochs 1` entry point read a local Fashion-MNIST subset with the original IDX format, transforms and labels. It received 8 training images and 4 test images. It completed embedding, one optimizer step, held-out classification, loss-history serialization, extraction and BCH decoding.

| Observation | Result in this run |
| --- | ---: |
| Coded bits compared | 1,462,528 |
| Raw bit accuracy | 99.9993% |
| Payload bits compared after BCH | 639,856 |
| Payload bit accuracy | 100% |
| Held-out classification accuracy | 0/4 |
| Epoch training loss | 8.0092 |

The loss and classification values describe one update on eight images. This verifies executable behavior and makes no estimate of converged classifier performance.

A separate `--model resnet --fast` run completed without loading image data. With random perturbations, the raw bit accuracy was 96.79% and the BCH payload accuracy was 99.94%. The random payload and sampled noise change between runs.

## Release adjustments

- Corrected the carrier-module reference in the examples and codec training scripts. Codec loading uses an explicit list of model and PyTorch module types with device-aware loading.
- Made dataset and checkpoint roots configurable and moved SST-2 imports into its loader. Corrected the local SST-2 dataset path.
- Isolated the fast path from dataset loading and applied its existing noise distribution to each selected layer's own parameters.
- Create output directories on demand and use the actual dataset name when saving the CV loss history.

The primary CV training and fast paths were executed. Text training, adversarial and joint codec training, full dataset schedules, and paper-level accuracy comparisons were outside this check.