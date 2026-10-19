# MARE: Multimodal Analogical Reasoning for Disease Evolution-Aware Radiology Report Generation

## Introduction
We introduce MARE, a model that formulates longitudinal radiology report generation as a multimodal analogical reasoning task. Following the Abduction–Mapping–Induction paradigm, MARE models latent relational structures underlying disease evolution by aligning lesion-level visual features across time and mapping them to the textual domain for temporally coherent and clinically meaningful report generation. To mitigate the spatial misalignment caused by patient positioning or imaging variations, we introduce an Adaptive Region Alignment (ARA) module for robust temporal correspondence. Additionally, we design Dual Evolution Consistency (DEC) losses to regularize analogical reasoning by enforcing temporal coherence in both the visual and textual evolution paths.

![MARE Architecture](images/fig31_00.png)

## Getting Started
### Installation

**1. Prepare the code and the environment**

Git clone our repository and install the requirements.

```bash
git clone https://github.com/gaoqingqing77/MARE.git
cd MARE
pip install -r requirements.txt
```


**2. Prepare the training dataset**

Longitudinal-MIMIC: you can download this dataset from [here](https://github.com/CelestialShine/Longitudinal-Chest-X-Ray) and download the images from [official website](https://physionet.org/content/mimic-cxr-jpg/2.0.0/).

After downloading the data, place it in the ./data folder.

### Training

```bash
bash scripts/train.sh
```

### Testing

```bash
bash scripts/test.sh
```

For CE metrics

```bash
python evalce/test_ce.py
```
### Third-party Evaluation Dependencies

Our evaluation pipeline uses the following third-party tools:

- **METEOR 1.5** ([Official Repository](https://github.com/cmu-mtlab/meteor)), licensed under LGPL v2.1.
- **Stanford CoreNLP 3.4.1** ([Official Website](https://stanfordnlp.github.io/CoreNLP/)), distributed under the applicable GPL terms.

These third-party JAR files are not included in this repository. Please obtain them from their official sources and place them in the following locations:

```text
evalcap/
├── meteor/
│   └── meteor-1.5.jar
└── tokenizer/
    └── stanford-corenlp-3.4.1.jar
```

Please follow the respective licenses and distribution terms of these tools.

## Pretrained Checkpoint

The pretrained MARE checkpoint is available in [GitHub Releases](https://github.com/gaoqingqing77/MARE/releases/tag/v1.0.0).

**Download:** [MARE_best.pth](https://github.com/gaoqingqing77/MARE/releases/download/v1.0.0/MARE_best.pth)

The checkpoint contains the trained MARE parameters. The corresponding pretrained backbone models and required dataset should be prepared separately.

Please specify the downloaded checkpoint using the `--delta_file` argument when running inference.

## Citation

If you find our work or code useful for your research, please consider citing our paper:

```bibtex
@article{gao2026mare,
  title={{MARE}: Multimodal Analogical Reasoning for Disease Evolution-Aware Radiology Report Generation},
  author={Gao, Qingqing and Liu, Tengfei and Li, Xiaoyan and Zhang, Xiaodan and Sun, Zhongfan and Wang, Boyue and Yin, Baocai and Liu, Zhaohui},
  journal={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={40},
  number={25},
  pages={21180--21188},
  year={2026},
  doi={10.1609/aaai.v40i25.39262},
  url={https://doi.org/10.1609/aaai.v40i25.39262}
}
```

## Acknowledgement

We would like to express our gratitude to the following projects for providing foundational code and inspiration for this work:

+ [R2GenGPT](https://github.com/wang-zhanyu/R2GenGPT)
+ [HC-LLM](https://github.com/TengfeiLiu966/HC-LLM)

These resources greatly contributed to the development and advancement of this project.

## License
This project is released under the [BSD 3-Clause License](LICENSE), except for third-party components that are subject to their respective licenses.

