# Experiments

## External resources

Run commands from the repository root. Put the two checkpoints from the [authors' resource archive](https://github.com/Chenyiax/model_steganography#experiment-data-download) in this layout. The 128 in each filename is the coded block length.

```text
models/
    encoder128.pth
    decoder128.pth
dataset/
    FashionMNIST/raw/       # Fashion-MNIST IDX files
    MNIST/raw/              # MNIST IDX files
    cifar-10-batches-py/    # CIFAR-10 Python batches
```

Only the selected dataset is needed. Torchvision creates its dataset directories on download. For an existing installation, point the loader at the directory containing the three dataset folders, and the model loader at the folder containing the two codec files. In Windows Command Prompt:

```bat
set "STEGO_DATA_ROOT=D:\datasets"
set "STEGO_MODEL_ROOT=D:\checkpoints\models"
```

## Image carriers

`--model` accepts `alexnet`, `resnet` (ResNet-18), `densenet` (DenseNet-121), `vgg16`, and `vit`. The input pipeline resizes images to 64 × 64. The MNIST loaders replicate the grayscale channel three times. Keep the image size and normalization used by the loader when substituting data.

```bash
python example_cv.py --model resnet --dataset fashionmnist --epochs 1
python example_cv.py --model resnet --dataset cifar10 --epochs 30 --lr 0.0001 --save
python example_cv.py --model resnet --fast
```

The training path uses cross-entropy and Adam. The default layer variance threshold is `--target_var 0.0002`. The fast path directly perturbs eligible linear and convolutional parameters with sampled noise, then runs extraction. These are two different experiments.

The console reports the fraction of correctly recovered bits before and after BCH decoding. A 128-bit coded block represents 56 payload bits in the supplied configuration. The two rates therefore have different denominators. Carrier classification accuracy is a separate task measure. Training loss is written to `data/train_loss_<carrier>_with_secret_<dataset>.pth`; change that directory with `STEGO_OUTPUT_ROOT`. With `--save`, the carrier is written to `models/<carrier>_with_secret.pth`.

## Text carriers and codec training

```bash
python -m pip install -r requirements-nlp.txt
python example_nlp.py --model lstm --epochs 1
```

The text example uses SST-2 and the `bert-base-uncased` tokenizer, sequences of 64 tokens, and a validation split from the training data. A saved Hugging Face dataset can be placed under `dataset/sst2/`. The alternative carrier is `--model transformer`.

The image example starts with the supplied codec. For a separate codec-training run, use `python joint_training.py --size 128 --epochs 1` to select the 128-bit architecture. This command writes to `models/encoder128.pth` and `models/decoder128.pth`; use a separate experiment directory for new checkpoints. The training budget is a user-controlled experiment parameter.