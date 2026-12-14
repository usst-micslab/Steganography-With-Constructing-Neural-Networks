# Steganography With Constructing Neural Networks

Chenyi Xu, Lin Huang, Chuan Qin, Guorui Feng, and Xinpeng Zhang

*IEEE Transactions on Circuits and Systems for Video Technology*, vol. 35, no. 10, pp. 9909–9921, 2025. [Paper](https://doi.org/10.1109/TCSVT.2025.3562553) · [Author's implementation](https://github.com/Chenyiax/model_steganography)

This implementation embeds a binary payload while constructing a carrier neural network. A learned encoder maps BCH-protected bit sequences to candidate parameter values. The embedding procedure selects eligible layers, adjusts the generated parameters to their initialization statistics, and installs them in the carrier. After task training, a learned decoder recovers bits from the carrier parameters. The image-classification example reports both the classifier's performance and the recovered payload.

## Run the vision example

From the project root, use a Python 3.10 environment with PyTorch and torchvision. The following command installs the versions used for the image example.

```bash
python -m pip install -r requirements.txt
```

Place `encoder128.pth` and `decoder128.pth` under `models/`. The vision loader uses `dataset/` for MNIST, Fashion-MNIST, and CIFAR-10 and can download the selected dataset on first use. The author publishes the codec files separately. [Experiment resources](https://github.com/Chenyiax/model_steganography#experiment-data-download)

```bash
python example_cv.py --model resnet --dataset fashionmnist --epochs 1
```

To test how well the payload survives sampled parameter noise, use the fast path. It runs without an image dataset.

```bash
python example_cv.py --model resnet --fast
```

## Experiments and outputs

| Component | Entry point | Purpose |
| --- | --- | --- |
| Parameter embedding and recovery | [model_steganography.py](model_steganography.py) | Select eligible layers, generate parameters and recover the payload |
| Image classification | [example_cv.py](example_cv.py) | Embed, train the classifier, evaluate and extract |
| Text classification | [example_nlp.py](example_nlp.py) | Use an LSTM or Transformer carrier on SST-2 |
| Codec training | [joint_training.py](joint_training.py) | Train the parameter encoder and bit decoder |
| Adversarial codec training | [training script](adversarial%20_training.py) | Refine the codec with a discriminator |

The vision example prints the number of encoded bits, the payload length, classification accuracy, and bit accuracy before and after BCH decoding. Training writes the loss history to `data/`. Add `--save` to keep a carrier checkpoint in `models/`. Dataset layout, carrier names, thresholds, and additional commands are in the [experiment guide](docs/EXPERIMENTS.md).

## Citation

```bibtex
@article{xu2025constructing,
  author  = {Xu, Chenyi and Huang, Lin and Qin, Chuan and Feng, Guorui and Zhang, Xinpeng},
  title   = {Steganography With Constructing Neural Networks},
  journal = {IEEE Transactions on Circuits and Systems for Video Technology},
  year    = {2025},
  volume  = {35},
  number  = {10},
  pages   = {9909--9921},
  doi     = {10.1109/TCSVT.2025.3562553}
}
```
