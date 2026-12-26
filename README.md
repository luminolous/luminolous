<div align="center">

<a href="https://luminolous.site"><img src="public/pixel/banner.svg" width="100%" alt="Arkananta, AI and robotics developer. Pixel-art banner: a wolf sleeping in front of a full moon."></a>

</div>

# <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-hi-dark.svg"><img src="public/pixel/title-hi-light.svg" width="451" alt="hi, Arkananta here"></picture>

Syauqi's here! (it's my real name). I study AI engineering at ITS, and almost everything I work on orbits one question that refuses to get smaller:

### _what did this network actually learn?_ 🔍

## <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-field-notes-dark.svg"><img src="public/pixel/title-field-notes-light.svg" width="224" alt="field notes"></picture>

<table width="100%">
<thead>
<tr><th align="left" width="140">Topic</th><th align="left">Details</th></tr>
</thead>
<tbody>
<tr><td><b>📍 Base</b></td><td>Surabaya, Indonesia</td></tr>
<tr><td><b>🎓 Studying</b></td><td>AI Engineering at Institut Teknologi Sepuluh Nopember (ITS)</td></tr>
<tr><td><b>🧠 Focus</b></td><td>Representation Learning · Generative Modelling · Robotics · Computational Neuroscience</td></tr>
<tr><td><b>📚 Reading</b></td><td>self-supervised learning, world models, neurotechnology, agentic AI, language models</td></tr>
<tr><td><b>🧰 Tools</b></td><td>Python, PyTorch, Transformers, Diffusers, Unsloth, OpenCV, ROS, MuJoCo, Next.js, FastAPI</td></tr>
<tr><td><b>📫 Status</b></td><td>open to research collaborations</td></tr>
</tbody>
</table>

<img src="public/pixel/divider.svg" width="100%" alt="">

## <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-open-questions-dark.svg"><img src="public/pixel/title-open-questions-light.svg" width="295" alt="open questions"></picture>

**1️⃣ what did it learn?**<br>
before I build anything on a model, I like to take it apart. which features did it pick up, and are they still there once I adapt it? most of the time that means LoRA-style adapters: nudge a language model toward a new language, then look at what moved inside. 🧩

**2️⃣ does it survive the trip?**<br>
then I drag it somewhere it has never been. a flow-matching model that learns to speak 🗣️, a diffusion model that gets an EEG embedding and tries to paint what the person was looking at 🎨. one kind of signal feeding a system built for another. when it works, nice. when it doesn't, that's usually the more interesting day.

**3️⃣ can it move something?**<br>
EEG again, but this time the target is intent: decode what someone is trying to do, hand it to a simulated robot arm 🦾, and compare ways of mapping that signal onto the joints. the arm still has to go where you meant, so there's inverse kinematics hiding in here too.

## <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-on-the-workbench-dark.svg"><img src="public/pixel/title-on-the-workbench-light.svg" width="338" alt="on the workbench"></picture>

a few picks. the full pile lives on my [website](https://luminolous.site). 🌐

- 🗣️ **Language models**
  - [**_X-LoRA bilingual_**](https://huggingface.co/lumicero/Qwen2.5-bilingual-xlora): a mixture of LoRA experts on Qwen2.5-0.5B-Instruct that switches between English and Indonesian. There's a [demo Space](https://huggingface.co/spaces/lumicero/cross-lingual-waguri-ai) too.
- 🧠 **Brains and signals**
  - [**_Where the Brain Goes Quiet_**](https://github.com/luminolous/quiet-cortex): YOLO11 and Faster R-CNN finding event-related desynchronization in motor-imagery EEG spectrograms. Wrote it up on [Medium](https://medium.com/@luminolous/where-the-brain-goes-quiet-743c298e3d7d). ✍️
  - [**_EEG-BandMamba_**](https://github.com/luminolous/EEG-BandMamba): a frequency-aware Mamba encoder that maps EEG into CLIP image space for visual decoding.
  - [**_ARBOR_**](https://luminolous.github.io/Arbor/): neurites grow by space colonization, find each other and carry signals, right in the browser. 🌱
- 🤖 **Robots**
  - [**_mi-control-mapping_**](https://github.com/luminolous/mi-control-mapping): one motor-imagery decoder, four control mappings, replayed through a simulated arm to see how much the mapping matters. ([paper](https://doi.org/10.5281/zenodo.22460203) 📄)
  - [**_DIFFIK-PANDA_**](https://github.com/luminolous/diffik-panda): a damped-least-squares solver chasing a 6-DoF target until the Jacobian runs out of rank.
- 🔭 **Vision and 3D**
  - [**_HFI-UNet_**](https://github.com/luminolous/HFI-UNet): Hessian-derived geometry fed into a U-Net to segment nuclei in H&E slides.
  - [**_ARCA_**](https://github.com/luminolous/ARCA): a 3D viewer for Indonesian cultural artifacts reconstructed from a single photo. 🏺

## <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-activity-dark.svg"><img src="public/pixel/title-activity-light.svg" width="185" alt="activity"></picture>

<img src="https://raw.githubusercontent.com/luminolous/luminolous/output/activity.svg" width="100%" alt="Bar chart of my GitHub contributions over the last 31 days">

## <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-commit-activity-dark.svg"><img src="public/pixel/title-commit-activity-light.svg" width="311" alt="commit activity"></picture>

<img src="https://raw.githubusercontent.com/luminolous/luminolous/output/commits.svg" width="100%" alt="My GitHub contribution calendar for the last year, with a wolf keeping watch under it">

## <picture><source media="(prefers-color-scheme: dark)" srcset="public/pixel/title-send-a-signal-dark.svg"><img src="public/pixel/title-send-a-signal-light.svg" width="254" alt="send a signal"></picture>

if something here overlaps with what you're working on, tell me, I'd like to hear about it. 🌙 off the clock I also read about quantum computing, nanotechnology and nuclear fusion, _no business being into these, still am_.

<div align="center">

<a href="https://medium.com/@luminolous"><img src="public/pixel/btn-medium.svg" height="36" alt="Medium"></a>
<a href="https://huggingface.co/lumicero"><img src="public/pixel/btn-hf.svg" height="36" alt="Hugging Face"></a>
<a href="https://www.kaggle.com/luminolous"><img src="public/pixel/btn-kaggle.svg" height="36" alt="Kaggle"></a>
<a href="https://linkedin.com/in/syauqi-nabil-tasri"><img src="public/pixel/btn-linkedin.svg" height="36" alt="LinkedIn"></a>
<a href="https://orcid.org/0009-0001-0358-1811"><img src="public/pixel/btn-orcid.svg" height="36" alt="ORCID"></a>
<a href="mailto:syauqinabil132@gmail.com"><img src="public/pixel/btn-mail.svg" height="36" alt="Email"></a>

</div>
